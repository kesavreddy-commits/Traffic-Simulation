def simulate_traffic_detailed(green_time, initial_delay, crossing_time, decay_rate=0.10, static_threshold=1.0):
    """
    Simulates traffic with a report on startup delay, conditional static delay,
    and total time elapsed.
    """
    cars_passed = 0
    current_car_start_at = 0
    current_delay = initial_delay
    
    # Header for the report
    header = f"{'Car #':<6} | {'Startup Delay':<14} | {'Static Add':<10} | {'Total Delay':<11} | {'Clears At':<10}"
    print(header)
    print("-" * len(header))

    while True:
        # Determine if static delay (1s) applies
        static_add = 1.0 if current_delay < static_threshold else 0.0
        total_reaction_time = current_delay + static_add
        
        # Calculate timing
        this_start_time = current_car_start_at + total_reaction_time
        this_finish_time = this_start_time + crossing_time
        
        if this_finish_time <= green_time:
            cars_passed += 1
            
            # Print row with all delay components
            print(f"{cars_passed:<6} | {current_delay:<14.2f} | {static_add:<10.1f} | {total_reaction_time:<11.2f} | {this_finish_time:<10.2f}")
            
            # Setup for next car
            current_car_start_at = this_start_time
            current_delay *= (1 - decay_rate)
        else:
            break
            
    return cars_passed

# --- Programmable Variables ---
GREEN_DURATION   = 30.0   
INITIAL_DELAY    = 2.0    
STATIC_THRESHOLD = 1.0    
CROSS_TIME       = 3.0    
DECAY            = 0.10   

total = simulate_traffic_detailed(GREEN_DURATION, INITIAL_DELAY, CROSS_TIME, DECAY, STATIC_THRESHOLD)

print("-" * 60)
print(f"Total Throughput: {total} cars")
