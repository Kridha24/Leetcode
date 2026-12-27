class Solution:
    def trafficSignal(self, timer: int) -> str:
        if 30 < timer <= 90:
            return "Red"
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        else:
            return "Invalid"

               

        