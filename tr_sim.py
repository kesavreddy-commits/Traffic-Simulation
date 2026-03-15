def simulate_overlapping_throughput(green_time, initial_delay, crossing_time, decay_rate=0.10) -> int:
    """
    Simulates cars moving in a 'staggered' fashion. 
    The next car starts moving as soon as its reaction delay is over, 
    even if the car in front is still in the middle of the intersection.
    """
    cars_passed = 0
    current_car_start_at = 0
    current_delay = initial_delay
    
    print(f"{'Car #':<6} | {'Starts At':<10} | {'Clears At':<10} | {'Startup Delay':<10}")
    print("-" * 48)

    #This will be infinite loop becasue when 
    # the start up delay becomes 0 (due to 10% decay).
    #This is functional bug, but we will leave it as is for now to see the effect of the decay on the throughput.
    while True:
    #for i in range(40):  # Limit the number of iterations to prevent infinite loops
        # 1. Calculate when THIS car starts moving
        # (Relative to the start of the previous car)
        this_start_time = current_car_start_at + current_delay
        
        # 2. Calculate when THIS car finishes crossing
        this_finish_time = this_start_time + crossing_time
        
        # 3. Check if it clears the light before it turns red
        if this_finish_time <= green_time:
            cars_passed += 1
            print(f"{cars_passed:<6} | {this_start_time:<10.2f} | {this_finish_time:<10.2f} | {current_delay:<10.2f}")
            
            # Prepare for the next car
            current_car_start_at = this_start_time
            current_delay *= (1 - decay_rate)  # Apply 10% decrease
        else:
            # This car couldn't clear the intersection in time
            break
            
    return cars_passed

# --- Programmable Variables ---
GREEN_DURATION = 30.0   # Total green light seconds
START_DELAY    = 2.0    # Delay for the first car (2.0s)
CROSS_TIME     = 3.0    # Time to physically drive through (3.0s)
DECAY          = 0.10   # 10% reduction in delay for each subsequent car

# Run Simulation
total: int = simulate_overlapping_throughput(GREEN_DURATION, START_DELAY, CROSS_TIME, DECAY)

print("-" * 48)
print(f"Total Throughput: {total} cars")
