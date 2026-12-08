class Command:
    def execute(self):
        pass
    def undo(self):
        pass

class Light:
    def on(self):
        print('light is on')
    def off(self):
        print('light is off')

class Fan:
    def on(self):
        print('Fan is on')
    def off(self):
        print('fan is off')
    
class LightCommand(Command):
    def __init__(self,light):
        self.light=light
    def execute(self):
        self.light.on()
    def undo(self):
        self.light.off()
    
class fanCommand(Command):
    def __init__(self,fan):
        self.fan=fan
    def execute(self):
        self.fan.on()
    def undo(self):
        self.fan.off()


class RemoteController:
    num_buttons=4
    def __init__(self):
        self.buttons=[None]*self.num_buttons
        self.buttonPressed=[False]*self.num_buttons
        
    def setCommand(self,idx,cmd):
        if 0<=idx<self.num_buttons:
            self.buttons[idx]=cmd
            self.buttonPressed[idx]=False
            
    def pressButton(self,idx):
        if 0<=idx<self.num_buttons and self.buttons[idx] is not None:
            if not self.buttonPressed[idx]:
                self.buttons[idx].execute()
            else:
                self.buttons[idx].undo()

            self.buttonPressed[idx] = not self.buttonPressed[idx]
        else:
            print("No command assigned at button", idx)
            
livingRoomLight = Light()
ceilingFan = Fan()          
remote = RemoteController()

remote.setCommand(0, LightCommand(livingRoomLight))
remote.setCommand(1, fanCommand(ceilingFan))

print("--- Toggling Light Button 0 ---")
remote.pressButton(0)
remote.pressButton(0)

print("--- Toggling Fan Button 1 ---")
remote.pressButton(1)
remote.pressButton(1)

print("--- Pressing Unassigned Button 2 ---")
remote.pressButton(2)
