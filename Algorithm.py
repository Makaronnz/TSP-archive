import pandas as pd
import math
import random

def parse_tsp_file(file_path):
    """
    Parses a TSP file and returns a DataFrame with city information.
    
    Args:
        file_path (str): The path to the TSP file.
        
    Returns:
        pd.DataFrame: A DataFrame containing city ordering number, x_location, and y_location.
    """
    with open(file_path, 'r') as file:
        lines = file.readlines()
    
    # Extract city data
    city_data = []
    for line in lines:
        if line.strip() and not line.startswith('EOF') and not line.startswith('NAME'):
            parts = line.split()
            if len(parts) == 3:
                city_number = int(parts[0])
                x_location = float(parts[1])
                y_location = float(parts[2])
                city_data.append((city_number, x_location, y_location))
    
    # Create DataFrame
    df = pd.DataFrame(city_data, columns=['City Number', 'X Location', 'Y Location'])
    return df

def calculate_distance(city1, city2):
    """
    Calculates the Euclidean distance between two cities.
    
    Args:
        city1 (pd.Series): The first city (row from DataFrame).
        city2 (pd.Series): The second city (row from DataFrame).
        
    Returns:
        float: The distance between the two cities.
    """
    x1, y1 = city1['X Location'], city1['Y Location']
    x2, y2 = city2['X Location'], city2['Y Location']
    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return distance

def generate_random_solution(df):
    """
    Generates a random solution (ordered list of cities) from the given DataFrame.
    
    Args:
        df (pd.DataFrame): DataFrame containing city information.
        
    Returns:
        list: A random ordered list of city numbers.
    """
    cities = df['City Number'].tolist()
    random.shuffle(cities)
    return cities

def calculate_fitness(solution, df):
    """
    Calculates the fitness of a given solution (total distance).
    
    Args:
        solution (list): An ordered list of city numbers.
        df (pd.DataFrame): DataFrame containing city information.
        
    Returns:
        float: The total distance for the solution.
    """
    total_distance = 0.0
    for i in range(len(solution)):
        city1 = df.loc[df['City Number'] == solution[i]].iloc[0]
        city2 = df.loc[df['City Number'] == solution[(i + 1) % len(solution)]].iloc[0]
        total_distance += calculate_distance(city1, city2)
    return total_distance

def print_solution(solution, fitness):
    """
    Prints the solution in a readable format along with its fitness score.
    
    Args:
        solution (list): An ordered list of city numbers.
        fitness (float): The fitness score of the solution.
    """
    solution_str = ' '.join(map(str, solution))
    print(f"Solution: {solution_str} | Fitness: {fitness}")

def greedy_algorithm(df, start_city):
    """
    Implements a greedy algorithm to find a solution starting from a given city.
    
    Args:
        df (pd.DataFrame): DataFrame containing city information.
        start_city (int): The starting city number.
        
    Returns:
        list: An ordered list of city numbers representing the solution.
    """
    unvisited = df['City Number'].tolist()
    unvisited.remove(start_city)
    solution = [start_city]
    
    current_city = start_city
    
    while unvisited:
        nearest_city = min(unvisited, key=lambda city: calculate_distance(df.loc[df['City Number'] == current_city].iloc[0], df.loc[df['City Number'] == city].iloc[0]))
        solution.append(nearest_city)
        unvisited.remove(nearest_city)
        current_city = nearest_city
    
    return solution

# Test cases for the parser function
if __name__ == "__main__":
    # Test with berlin11_modified.tsp
    df_berlin11 = parse_tsp_file('berlin11_modified.tsp')
    print("Berlin 11 DataFrame:")
    print(df_berlin11)

    # Test with berlin52.tsp
    df_berlin52 = parse_tsp_file('berlin52.tsp')
    print("\nBerlin 52 DataFrame:")
    print(df_berlin52)

    # Run greedy algorithm for every possible starting city in berlin11
    best_fitness = float('inf')
    best_solution = None

    for city in df_berlin11['City Number']:
        solution = greedy_algorithm(df_berlin11, city)
        fitness = calculate_fitness(solution, df_berlin11)
        print_solution(solution, fitness)

        if fitness < best_fitness:
            best_fitness = fitness
            best_solution = solution

    print("\nBest Solution:")
    print_solution(best_solution, best_fitness)
