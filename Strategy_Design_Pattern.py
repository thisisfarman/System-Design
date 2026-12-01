class WalkableRobot:
  def walk(self):
    pass

class NormalWalk(WalkableRobot):
  def walk(self):
    print("walking normally.............")
class NoWalk(WalkableRobot):
  def walk(self):
    print("cannot walk")

class TalkableRobot:
  def talk(self):
    pass

class NormalTalk(TalkableRobot):
  def talk(self):
    print("Talking normally.........")

class NoTalk(TalkableRobot):
  def talk(self):
    print("cannot talk")

class FlyableRobot:
  def fly(self):
    pass
class NormalFly(FlyableRobot):
  def fly(self):
    print("normally flying")

class JetFly(FlyableRobot):
  def fly(self):
    print("flying through jet")

class Robot:
  def __init__(self,w,f,t):
    self.walkBehaviour=w
    self.flyingBehaviour=f
    self.talkBehaviour=t
  def walk(self):
    self.walkBehaviour.walk()
  def fly(self):
    self.flyingBehaviour.fly()
  def talk(self):
    self.talkBehaviour.talk()


class CompanionRobot(Robot):
  def projection(self):
    print("Displaying friendly companion features")

robot1=CompanionRobot(
       NormalWalk(),NormalTalk(),NoFly()
)
robot1.walk()
robot1.talk()
robot1.fly()
robot1.projection()
