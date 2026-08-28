from Emailer import Emailer
from Texter import Texter

class Notifier(Emailer, Texter):
    def priotory1Notification(self, msg):
        super().sendEmail(msg)
        
    def priotory2Notification(self, msg):
        super().sendText(msg)
    
    def priotory3Notification(self, msg):
        super().sendEmail(msg)
        super().sendText(msg)