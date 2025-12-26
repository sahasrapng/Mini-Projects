import datetime
import math

def moon_phase(day, month, year):
    if month <= 2:
        year -= 1
        month += 12
    
    a = math.floor(year / 100)
    b = 2 - a + math.floor(a / 4)
    
    jd = math.floor(365.25 * (year + 4716)) + math.floor(30.6001 * (month + 1)) + day + b - 1524
    days_since_new = math.fmod(29.53058867 * (jd - 2451550.1) / 29.53058867 + 0.5, 1.0)

    phases = [
        "🌑 New Moon", "🌒 Waxing Crescent", "🌓 First Quarter", 
        "🌔 Waxing Gibbous", "🌕 Full Moon", "🌖 Waning Gibbous", 
        "🌗 Last Quarter", "🌘 Waning Crescent"
    ]
    
    phase_index = min(int(days_since_new * 8), 7)
    return phases[phase_index], round(days_since_new * 100, 1)
if __name__ == "__main__":
    print("Enter date (DD MM YYYY): ", end="")
    inputs = input().strip().split()
    day, month, year = int(inputs[0]), int(inputs[1]), int(inputs[2])
    
    phase_name, illumination = moon_phase(day, month, year)
    
    print(f"\nMoon phase on {day:02d}/{month:02d}/{year}: {phase_name}")
    print(f"({illumination}% illuminated)")
