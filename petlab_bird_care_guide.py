"""Bird Care Guide - species-specific diet, cage, and routine plans."""
from dataclasses import dataclass

@dataclass
class Species:
    name: str; weight_g: int; lifespan: str; cage_cm: tuple; sleep_h: int
    noise: int; talk: int; diet: dict  # pellets/veg/seed/fruit %

SPECIES = {
    "budgie": Species("Budgerigar", 35, "10-15 yrs", (60,40,50), 11, 2, 2,
                      {"pellets":50,"vegetables":30,"seed":15,"fruit":5}),
    "cockatiel": Species("Cockatiel", 95, "20-25 yrs", (80,50,60), 11, 3, 2,
                         {"pellets":55,"vegetables":30,"seed":10,"fruit":5}),
    "lovebird": Species("Lovebird", 50, "15-20 yrs", (60,45,50), 11, 3, 1,
                        {"pellets":50,"vegetables":35,"seed":10,"fruit":5}),
    "african_grey": Species("African Grey", 450, "40-60 yrs", (90,70,120), 12, 4, 5,
                            {"pellets":60,"vegetables":25,"seed":5,"fruit":10}),
    "macaw": Species("Blue & Gold Macaw", 1000, "50+ yrs", (120,90,150), 12, 5, 4,
                     {"pellets":55,"vegetables":25,"seed":10,"fruit":10}),
}
TOXIC = ["avocado", "chocolate", "caffeine", "onion", "garlic", "apple seeds", "salt", "alcohol"]

def daily_food_g(sp):
    # Birds eat roughly 10-15% of body weight daily (dry equivalent lower for large)
    return sp.weight_g * (0.12 if sp.weight_g < 200 else 0.08)

def cage_volume_l(sp):
    w, d, h = sp.cage_cm
    return w * d * h / 1000

def weekly_rotation():
    return {"Mon": "Foraging toy with hidden millet", "Tue": "Target training 10 min",
            "Wed": "New vegetable introduction", "Thu": "Shredding toy rotation",
            "Fri": "Recall / step-up practice", "Sat": "Bath / misting + cage deep clean",
            "Sun": "Free-flight (bird-proofed room) + weigh-in"}

def report(key, bird_name):
    sp = SPECIES[key]
    food = daily_food_g(sp)
    print(f"=== {bird_name} the {sp.name} ({sp.weight_g} g, lifespan {sp.lifespan}) ===")
    print(f"Cage min: {sp.cage_cm[0]}x{sp.cage_cm[1]}x{sp.cage_cm[2]} cm ({cage_volume_l(sp):.0f} L), bar spacing by species")
    print(f"Sleep: {sp.sleep_h} h dark/quiet | Noise: {'#'*sp.noise} | Talking: {'#'*sp.talk}")
    print(f"Food: ~{food:.0f} g/day -> " + ", ".join(f"{k} {food*v/100:.0f}g ({v}%)" for k, v in sp.diet.items()))
    print("Never feed:", ", ".join(TOXIC))
    for day, task in weekly_rotation().items():
        print(f"  {day}: {task}")
    print()

if __name__ == "__main__":
    report("budgie", "Mithu")
    report("cockatiel", "Sunny")
    report("african_grey", "Professor")

# --- Extra: training, safety, and health signs ---
def target_training_plan(days=7):
    steps=["Show target stick, reward any look","Reward beak touch on target",
           "Move target 5cm, reward following","Target to a perch","Target into carrier (door open)",
           "Close carrier door 5 seconds, reward","Short carrier carry around room"]
    return {f"Day {i+1}":s for i,s in enumerate(steps[:days])}

def household_hazards():
    return ["Teflon/non-stick fumes","Ceiling fans while flying","Open windows/doors",
            "Other pets unsupervised","Scented candles/aerosols","Lead/zinc in cage paint"]

def health_red_flags():
    return ["Fluffed up and lethargic","Tail bobbing while breathing","Discharge from eyes/nares",
            "Weight loss >10%","Change in droppings >24h","Sitting on cage floor"]

def out_of_cage_hours(sp):
    return 4 if sp.weight_g>=200 else 2

if __name__=="__main__":
    for d,s in target_training_plan().items(): print(f"  {d}: {s}")
    print("Hazards:", "; ".join(household_hazards()))
    print("See avian vet if:", "; ".join(health_red_flags()))
    print("Out-of-cage target: budgie", out_of_cage_hours(SPECIES["budgie"]),
          "h/day, grey", out_of_cage_hours(SPECIES["african_grey"]), "h/day")

def cage_cleaning_schedule():
    return {"daily": "Change cage liner, wash food/water bowls",
            "weekly": "Wipe bars/perches, rotate toys",
            "monthly": "Deep clean with bird-safe disinfectant, check for rust/damage"}

if __name__ == "__main__":
    print("Cage cleaning:", cage_cleaning_schedule())
