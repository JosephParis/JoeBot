import os
import discord
import requests
from game import game  
from canvasapi import Canvas
import json
from discord.ext import commands
from replit import db
from keep_alive import keep_alive
canvas_token = os.getenv('Canvas_token')
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)
#cr_bot = commands.Bot(command_prefix='!cr')
#discord = os.getenv('discord_bot_token')
cr = os.getenv('clash_royale_token')
#pwd = os.getenv('pwd')
#nyt = os.getenv('nyt')
#URL = "https://api.nytimes.com/svc/search/v2/articlesearch.json?q=election&api-key=yourkey"

async def clash_royale(user):
  await user.send('Enter your clash royale id:')
  msg = await bot.wait_for('message')
  id = msg.content
  id = id[1:]
  payload = {'key': cr}
  headers = {"Authorization": f"Bearer {cr}"}
  response = requests.get(f"https://proxy.royaleapi.dev/v1/players/%23{id}", params=payload, headers=headers)
  data = response.json()
  response.headers.get("X-RateLimit-Remaining")
  result = ''
  result += 'name: ' + data['name'] + '\n'
  result += 'wins: ' + str(data['wins']) + '\n'
  result += '3 crown wins: ' + str(data['threeCrownWins']) + '\n'
  result += 'losses: ' + str(data['losses']) + '\n'
  #result += 'achievements: ' + str(data['achievements']) + '\n'
  result += 'Favorite Card: ' + str(data['currentFavouriteCard']) + '\n'
  #result += 'Current Deck: ' + str(data['currentDeck']) + '\n'
  #await user.send(data['losses'])
  #deckList = []
  deckLink = 'https://link.clashroyale.com/deck/en?deck='
  for card in data['currentDeck']:
    deckLink += str(card['id']) + ';'
    #decklist += card
  validationDeck = ''
  deckLink = deckLink[:-1]
  await user.send(result)
  await user.send(f'To connect discord with your account, play a game with {validationDeck}')
  await user.send(deckLink)
  #return data['wins']

@bot.command()
async def setup(ctx):
  user = ctx.author
  games = {
  1: game('Clash Royale', user, clash_royale),
  2: game('Valorant', user,clash_royale),
  3: game('Hearthstone', user, clash_royale),
  4: game('Clash of Clans', user, clash_royale),
  5: game('Brawl Stars', user, clash_royale)
  }
  def check(m):
    try: 
      int(m.content) 
      return True 
    except ValueError: 
      return False
    return m.content
  game_list = '_ \n'
  for num in games:
    menu_game = games[num]
    name = menu_game.get_name()
    game_list += "{}: {}".format(num,name) + '\n'
  await user.send(game_list)
  await user.send('Enter the number for the game you want to setup:')
  msg = await bot.wait_for('message', check=check)
  key = int(msg.content)
  selected_game = games[key]
  await user.send(selected_game.get_name())
  await selected_game.run_game_function()

@bot.command()
async def testing(ctx):
  user = ctx.author
  await user.send('testing')

keep_alive()
bot.run(os.getenv('discord_bot_token'))