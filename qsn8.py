class Time:
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
    def __eq__(self, other):
        if isinstance(other, Time):
            return (self.hours == other.hours and
                    self.minutes == other.minutes and
                    self.seconds == other.seconds)
        return False
    def display(self):
        print(f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}")
time1 = Time(10, 30, 45)
time2 = Time(10, 30, 45)
time3 = Time(11, 15, 20)
print(time1 == time2)
print(time1 == time3) 
