import random


class SinglePointCrossover:
    """Single-point crossover operator."""
    
    def crossover(self, parent1_genome, parent2_genome):
        length = len(parent1_genome)
        
        if length <= 1:
            return parent1_genome[:], parent2_genome[:]
        
        point = random.randint(1, length - 1)

        child1 = parent1_genome[:point] + parent2_genome[point:]
        child2 = parent2_genome[:point] + parent1_genome[point:]

        return child1, child2


class UniformCrossover:
    """Uniform crossover operator."""
    
    def __init__(self, prob_swap=0.5):
        """
        Args:
            prob_swap: Probability of swapping genes between parents
        """
        self.prob_swap = prob_swap
    
    def crossover(self, parent1_genome, parent2_genome):
        """
        Perform uniform crossover.
        
        Args:
            parent1_genome: First parent genome (list of ints)
            parent2_genome: Second parent genome (list of ints)
        
        Returns:
            Tuple of (child1_genome, child2_genome)
        """
        length = len(parent1_genome)
        
        child1 = []
        child2 = []
        
        for i in range(length):
            if random.random() < self.prob_swap:
                # Swap genes
                child1.append(parent2_genome[i])
                child2.append(parent1_genome[i])
            else:
                # Keep genes
                child1.append(parent1_genome[i])
                child2.append(parent2_genome[i])
        
        return child1, child2
