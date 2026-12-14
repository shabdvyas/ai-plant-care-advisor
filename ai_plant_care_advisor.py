"""AI Plant Care Advisor - seasonal watering and light guidance."""
from dataclasses import dataclass

@dataclass
class Plant:
    name: str; water_days: int; light_hours: float; humidity: str; temp: tuple; tip: str

PLANTS={
 "money plant": Plant("Money Plant",7,4,"medium",(18,32),"Trim leggy vines to keep it bushy."),
 "snake plant": Plant("Snake Plant",14,3,"low",(15,35),"Overwatering is its biggest risk."),
 "rose": Plant("Rose",3,6,"medium",(16,30),"Water at the base to avoid leaf disease."),
 "tulsi": Plant("Tulsi (Holy Basil)",2,6,"medium",(20,35),"Pinch flower heads for more leaves."),
 "aloe vera": Plant("Aloe Vera",14,6,"low",(18,35),"Use gritty, fast-draining soil."),
 "monstera": Plant("Monstera",7,5,"high",(18,30),"Give it a moss pole to climb."),
 "marigold": Plant("Marigold",3,6,"medium",(18,32),"Deadhead spent blooms for more flowers."),
 "fern": Plant("Fern",4,3,"high",(16,28),"Mist fronds in dry weather."),
}
SEASON_FACTOR={"summer":0.7,"monsoon":1.4,"winter":1.6,"spring":1.0,"autumn":1.2}

def advise(plant_key, season="summer", pot_litres=2.0, indoor=True):
    p=PLANTS[plant_key.lower()]
    factor=SEASON_FACTOR.get(season.lower(),1.0)
    days=max(1,round(p.water_days*factor))
    ml=int(pot_litres*250*(1.2 if season.lower()=="summer" else 0.8 if season.lower()=="winter" else 1.0))
    light=p.light_hours if not indoor else p.light_hours
    return {"plant":p.name,"season":season.title(),"water_every_days":days,"water_ml":ml,
            "light_hours":light,"humidity":p.humidity,"ideal_temp_c":p.temp,"tip":p.tip,
            "next_water_in_days":days}

def diagnose(symptom):
    table={"yellow leaves":"Likely overwatering or poor drainage; check soil moisture before watering.",
           "brown tips":"Low humidity or salt build-up; mist leaves and flush soil monthly.",
           "drooping":"Underwatering or root stress; water deeply and check roots.",
           "pale leaves":"Not enough light; move closer to a bright window gradually.",
           "white spots":"Possible mealybugs; wipe with diluted neem oil solution."}
    return table.get(symptom.lower(),"Inspect light, water, and pests; change one factor at a time.")

def main():
    print("=== AI Plant Care Advisor (demo) ===")
    for key,season in [("money plant","summer"),("rose","winter"),("snake plant","monsoon"),("tulsi","summer")]:
        a=advise(key,season,pot_litres=3)
        print(f"\n{a['plant']} in {a['season']}: water {a['water_ml']} ml every {a['water_every_days']} day(s), "
              f"{a['light_hours']}h light, {a['humidity']} humidity, {a['ideal_temp_c'][0]}-{a['ideal_temp_c'][1]}C")
        print(" Tip:",a["tip"])
    print("\nDiagnosis - yellow leaves:",diagnose("yellow leaves"))

if __name__=="__main__":
    main()
