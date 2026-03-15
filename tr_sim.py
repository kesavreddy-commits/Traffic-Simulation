# This Python script simulates traffic processes at green lights, modeling how cars pass
# based on startup delays, randomness, and other effects. 
# It runs 1,000 trials with random green durations (10-90 seconds), calculating cars passed and throughput (cars/second).
# Some key features include decaying reaction times, a 10% chance of extra delays, and adjustments for cars at different speeds.
# Outputs include average, max, min, and most common throughput.
# Finally, it visualizes results via a plot of throughput vs. green time.



# Add extra time for the tail cars to travel the extra distance.
# Tail cars cross the distance faster than the head cars. Becasue they catch up speed.
# but it can change a left-right turnings vs stright, street vs expressway, etc.
import random

# create a debug level variable to control the amount of print statements
DEBUG_LEVEL = 5
# ... (simulate_traffic_with_randomness function remains unchanged here) ...
def simulate_traffic_with_randomness(green_time, initial_delay, crossing_time, decay_rate=0.10, static_threshold=1.0):
    """
    Simulates cars with decaying startup delay, a conditional 1s static delay,
    and a 10% chance of an additional 1s random delay.
    """
    cars_passed = 0
    current_car_start_at = 0
    current_delay = initial_delay
    
    # Header for clarity
    if DEBUG_LEVEL > 10: 
        header = f"{'Car #':<6} | {'Startup Delay':<14} | {'Static Add':<10} | {'Random Add':<10} | {'Total Delay':<11} | {'Clears At':<10}"
        print(header)
        print("-" * len(header))

    while True:
        # 1. A min of static delay added for sure
        static_add = static_threshold if current_delay < static_threshold else 0.0
        
        # 2. Random 1s delay (10% chance)
        random_add = 1.0 if random.random() < 0.10 else 0.0
                
        # Add extra time for each subsequent car to account for extra distance
        # It takes approximately 1.02 seconds to cross one car length at a speed of 10 mph, 
        # 0.51 seconds at 20mph, 0.34 seconds at 30 mph, and 0.17 seconds at 60 mph.
        # So, 1.02 second for first 2 cars, 0.51 second for next 3 cars, and 0.34 second for the rest of the cars.
        if cars_passed < 2:
            time_to_reach_light = (cars_passed) * 1.02
        elif cars_passed < 5:
            time_to_reach_light = (cars_passed - 2) * 0.51
        else:
            time_to_reach_light = (cars_passed - 5) * 0.34

        # Calculate total delay for this specific car
        total_reaction_time = current_delay + static_add + random_add + time_to_reach_light

        # Timing logic
        this_start_time = current_car_start_at + total_reaction_time
        this_finish_time = this_start_time + crossing_time
        
        if this_finish_time <= green_time:
            cars_passed += 1
            
            # Print row with all individual delay components
            # move this print statemnet under a debug level check
            if DEBUG_LEVEL > 10:                           
                print(f"{cars_passed:<6} | {current_delay:<14.2f} | {static_add:<10.1f} | {random_add:<10.1f} | {total_reaction_time:<11.2f} | {this_finish_time:<10.2f}")
            
            # Next car reacts from the moment THIS car starts moving
            current_car_start_at = this_start_time
            current_delay *= (1 - decay_rate)
        else:
            break
            
    return cars_passed

if __name__ == "__main__":
    trials = 1000
    cars_passed_list = []
    green_time_list = []
    throughputs = []
    throughputs_records = {}

    for i in range(trials):
        # Generate a random green duration for each trial
        random_green = random.uniform(10.0, 90.0)
        
        # Call the existing function with your programmable parameters
        count = simulate_traffic_with_randomness(
            green_time=random_green, 
            initial_delay=2.0, 
            crossing_time=3.0, 
            decay_rate=0.10, 
            static_threshold=0.20
        )
        cars_passed_list.append(count)
        green_time_list.append(random_green)
        #calculate throughput per second for this trial and print it
        throughputs.append(round(count / random_green, 2))
        if throughputs[-1] not in throughputs_records:
            throughputs_records[throughputs[-1]] = []
        throughputs_records[throughputs[-1]].append([count, random_green])
        # print if debug level > 5
        if DEBUG_LEVEL > 5:
            print(f"Trial {i+1}: Green Duration = {random_green:.2f} seconds, Cars Passed = {count}, Throughput = {throughputs[-1]:.2f} cars/sec")

    # 
    avg_throughput = sum(throughputs) / trials
    print(f"\nAverage Throughput: {avg_throughput:.2f} cars/sec")

    # Summary Statistics      
    print(f"\nSimulation Summary over {trials} Trials")
    print(f"---------------------------------------")
    #avg_throughput = sum(all_results) / trials
    #print(f"Average Throughput: {avg_throughput:.2f} cars") I dont see a value in this stat
    #print the records from throughputs_records for the max throughput  
    max_throughput = max(throughputs)
    print(f"Max Throughput:     {max_throughput:.2f} cars/sec")    
    for record in throughputs_records[max_throughput]:
        print(f"  Cars Passed: {record[0]}, Green Duration: {record[1]:.2f} seconds")
    #print the records from throughputs_records for the min throughput    
    min_throughput = min(throughputs)
    print(f"Min Throughput:     {min_throughput:.2f} cars/sec")
    if DEBUG_LEVEL > 5:
        for record in throughputs_records[min_throughput]:
            print(f"  Cars Passed: {record[0]}, Green Duration: {record[1]:.2f} seconds")
    # print the most common throughput and its records    
    most_common_throughput = max(throughputs_records, key=lambda k: len(throughputs_records[k]))
    print(f"Most Common Throughput: {most_common_throughput:.2f} cars/sec")
    if DEBUG_LEVEL > 5:
       for record in throughputs_records[most_common_throughput]:
          print(f"  Cars Passed: {record[0]}, Green Duration: {record[1]:.2f} seconds")
    
    #plot a graph of the throughputs using matplotlib
    import matplotlib.pyplot as plt
    plt.hist(throughputs, bins=20, edgecolor='black')
    plt.title('Distribution of Throughputs')
    # add a vertical line for the average throughput
    plt.axvline(avg_throughput, color='red', linestyle='dashed', linewidth=1)
    plt.xlabel('Throughput (cars/sec)')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.75)
    plt.show()
    #plot a graph of the throughputs using matplotlib with a scatter plot of throughput vsgreen duration
    plt.scatter(green_time_list, throughputs, alpha=0.5)
    plt.title('Throughput vs Green Duration')
    plt.xlabel('Green Duration (seconds)')
    plt.ylabel('Throughput (cars/sec)')
    plt.grid()
    plt.show()

