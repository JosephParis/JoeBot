class game:
  def __init__(self, name, user, fun):
    self._name = name
    self._user = user
    self.game_function = fun 

  def get_name(self):
    return self._name

  def get_user(self):
    return self._user
  
  async def run_game_function(self):
    await self.game_function(self._user)

  