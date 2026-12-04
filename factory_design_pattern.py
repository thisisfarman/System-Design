class Burger:
    def prepare(self):
        pass
    
class BasicBurger(Burger):
    def prepare(self):
        print('preparing basic burger with bun,patty, and ketchup')
        
class StandardBurger(Burger):
    def prepare(self):
        print('preparing standard burger with bun,patty, and ketchup')
        
class BasicWheatBurger(Burger):
    def prepare(self):
        print('preparing BasicWheatBurger  with bun,patty, and ketchup')
        
class StandardWheatBurger(Burger):
    def prepare(self):
        print("Preparing Standard Wheat Burger with bun, patty, cheese, and lettuce!")
class PremimumWheatBurger(Burger):
    def prepare(self):
        print('preparing  PremimumWheatBurger with bun,patty, and ketchup')
        
class GarlicBread:
    def prepare(self):
        pass
    
class BasicGarlicBread(GarlicBread):
    def prepare(self):
        print("Preparing Basic Garlic Bread with butter and garlic!")


class CheeseGarlicBread(GarlicBread):
    def prepare(self):
        print("Preparing Cheese Garlic Bread with extra cheese and butter!")


class BasicWheatGarlicBread(GarlicBread):
    def prepare(self):
        print("Preparing Basic Wheat Garlic Bread with butter and garlic!")


class CheeseWheatGarlicBread(GarlicBread):
    def prepare(self):
        print("Preparing Cheese Wheat Garlic Bread with extra cheese and butter!")

class MealFactory:
    def create_burger(self,burger_type)->Burger|None:
        pass
    def create_garlic(self,bread_type)->GarlicBread|None:
        pass

class Factory1(MealFactory):
    def create_burger(self, burger_type):
        if burger_type.lower()=='basic':
            return BasicBurger()
        elif burger_type.lower()=='standard':
            return StandardBurger()
        elif burger_type.lower()=='premium':
            return PremimumWheatBurger()
        else:
            print('Ivalid burger type')
            return None
    def create_garlic(self, bread_type):
        if bread_type.lower() == "basic":
            return BasicGarlicBread()

        elif bread_type.lower() == "cheese":
            return CheeseGarlicBread()

        else:
            print("Invalid Garlic bread type!")
            return None
        
class PremiumWheatBurger(Burger):
    def prepare(self):
        print("Preparing Premium Wheat Burger with gourmet bun, premium patty, cheese, lettuce, and secret sauce!")
class Factory2(MealFactory):
    def create_burger(self, burger_type):

        if burger_type.lower() == "basic":
            return BasicWheatBurger()

        elif burger_type.lower() == "standard":
            return StandardWheatBurger()

        elif burger_type.lower() == "premium":
            return PremiumWheatBurger()

        else:
            print("Invalid burger type!")
            return None

    def create_garlic_bread(self, bread_type):

        if bread_type.lower() == "basic":
            return BasicWheatGarlicBread()

        elif bread_type.lower() == "cheese":
            return CheeseWheatGarlicBread()

        else:
            print("Invalid Garlic bread type!")
            return None
        
        
        
        

def main():
     burger_type='basic'
     garlic_bread_type='cheese'
     meal_factory=Factory1()
     burger=meal_factory.create_burger(burger_type)
     garlic=meal_factory.create_garlic(garlic_bread_type)
     if burger is not None :
         burger.prepare()
     if garlic is not None:
         garlic.prepare()
     
     
if __name__=='__main__':
    main()
     
