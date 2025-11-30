class AC:
    def cool_wind(self):
        """制冷"""
        pass

    def hot_wind(self):
        """制热"""
        pass
    
class xiaomi_AC(AC):
    def cool_wind(self):
        print(None)

    def hot_wind(self):
        print(None)

class GREE_AC(AC):
    def cool_wind(self):
        print(None)

    def hot_wind(self):
        print(None)

def AC_hot_wind(ac: AC):
    ac.hot_wind()

xiaomi = xiaomi_AC()
GREE = GREE_AC()

AC_hot_wind(xiaomi)