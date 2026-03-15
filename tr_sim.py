#Add an extra random startup delay of 1 second for 10% of the cars.
# For folks looking at phones, or getting distracted by something else, 
# we can simulate that with a random chance of an additional 1 second delay for each car. 
# This will add some variability to the simulation and make it more realistic.
import random

def simulate_traffic_with_randomness(green_time, initial_delay, crossing_time, decay_rate=0.10, static_threshold=1.0):
    """
    Simulates cars with decaying startup delay, a conditional 1s static delay,
    and a 10% chance of an additional 1s random delay.
    """
    cars_passed = 0
    current_car_start_at = 0
    current_delay = initial_delay
    
    # Header for clarity
    header = f"{'Car #':<6} | {'Startup Delay':<14} | {'Static Add':<10} | {'Random Add':<10} | {'Total Delay':<11} | {'Clears At':<10}"
    print(header)
    print("-" * len(header))

    while True:
        # 1. Static 1s delay if startup delay is < 1s
        static_add = 1.0 if current_delay < static_threshold else 0.0
        
        # 2. Random 1s delay (10% chance)
        random_add = 1.0 if random.random() < 0.10 else 0.0
        
        # Calculate total delay for this specific car
        total_reaction_time = current_delay + static_add + random_add
        
        # Timing logic
        this_start_time = current_car_start_at + total_reaction_time
        this_finish_time = this_start_time + crossing_time
        
        if this_finish_time <= green_time:
            cars_passed += 1
            
            # Print row with all individual delay components
            print(f"{cars_passed:<6} | {current_delay:<14.2f} | {static_add:<10.1f} | {random_add:<10.1f} | {total_reaction_time:<11.2f} | {this_finish_time:<10.2f}")
            
            # Next car reacts from the moment THIS car starts moving
            current_car_start_at = this_start_time
            current_delay *= (1 - decay_rate)
        else:
            break
            
    return cars_passed

# --- Programmable Variables ---
GREEN_DURATION   = 30.0   # Extended the time for a better look at the random effect
INITIAL_DELAY    = 2.0    
STATIC_THRESHOLD = 1.0    
CROSS_TIME       = 3.0    
DECAY            = 0.10   

total = simulate_traffic_with_randomness(GREEN_DURATION, INITIAL_DELAY, CROSS_TIME, DECAY, STATIC_THRESHOLD)

print("-" * 70)
print(f"Total Throughput: {total} cars")

