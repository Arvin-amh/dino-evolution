import random


class RandomMutation:
    """Random mutation operator."""
    
    def __init__(self, mutation_rate, min_value, max_value, step=1):
        """
        Args:
            mutation_rate: Probability of mutating each gene
            min_value: Minimum gene value
            max_value: Maximum gene value
            step: Step size for perturbation
        """
        self.mutation_rate = mutation_rate
        self.min_value = min_value
        self.max_value = max_value
        self.step = step
    
    def mutate(self, genome):
        mutated = []
        
        for gene in genome:
            if random.random() < self.mutation_rate:
                if random.random() < 0.7:
                    direction = -1 if random.random() < 0.5 else 1
                    magnitude = random.randint(1, 3) * self.step
                    new_gene = gene + direction * magnitude
                else:
                    new_gene = random.randint(self.min_value, self.max_value)

                if new_gene < self.min_value:
                    new_gene = self.min_value
                elif new_gene > self.max_value:
                    new_gene = self.max_value

                mutated.append(int(new_gene))
            else:
                mutated.append(gene)
        
        return mutated




