import random
import numpy as np


class TournamentSelection:
    """Tournament selection operator."""
    
    def __init__(self, tournament_size):
        self.tournament_size = tournament_size
    
    def select(self, population, fitnesses):
        selected = []
        pop_size = len(population)
        
        
        for _ in range(pop_size):

            k = min(self.tournament_size, pop_size)
            indices = random.sample(range(pop_size), k)

            best_local_idx = max(indices, key=lambda idx: fitnesses[idx])
            selected.append(population[best_local_idx][:])  # copy genome

        return selected


class RouletteWheelSelection:
    """Fitness-proportionate (roulette wheel) selection operator."""
    
    def select(self, population, fitnesses):
        """
        Select individuals using roulette wheel selection.
        
        Args:
            population: List of genomes
            fitnesses: List of fitness values
        
        Returns:
            List of selected individuals (same size as population)
        """
        selected = []
        pop_size = len(population)
        
        # Handle negative or zero fitnesses by shifting
        min_fitness = min(fitnesses)
        if min_fitness <= 0:
            shifted_fitnesses = [f - min_fitness + 1 for f in fitnesses]
        else:
            shifted_fitnesses = fitnesses
        
        total_fitness = sum(shifted_fitnesses)
        
        # Avoid division by zero
        if total_fitness == 0:
            # If all fitnesses are equal, select randomly
            for _ in range(pop_size):
                selected.append(random.choice(population)[:])
            return selected
        
        # Calculate selection probabilities
        probabilities = [f / total_fitness for f in shifted_fitnesses]
        
        # Select individuals
        for _ in range(pop_size):
            selected_idx = np.random.choice(len(population), p=probabilities)
            selected.append(population[selected_idx][:])  # Copy genome
        
        return selected
