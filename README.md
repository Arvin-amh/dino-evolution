# Dino Evolution

A genetic algorithm learns when to jump in a deterministic side-scrolling obstacle course. A genome holds one jump distance per obstacle, and fitness rewards progress while penalizing unnecessary jumps.

## What it does

- Runs each candidate against the same fixed obstacle sequence, so different genomes can be compared on the same track.
- Represents a genome as one jump threshold per obstacle. During play the agent can wait or jump, and it attempts at most one jump per obstacle.
- Scores agents by obstacles passed and time alive, with a penalty for jumps. Training supports elitism, tournament or roulette selection, single-point or uniform crossover, and mutation.
- Saves the highest-scoring genome, can seed a later run from it, and can display a fitness plot or replay the agent in pygame.

## Repository contents

- `dino_evolution/algorithm/` — Parent selection, crossover, mutation, and the evolutionary loop.
- `dino_evolution/dino/` — Game logic and obstacle simulation.
- `dino_evolution/run_evolution.py` — Training entry point.
- `dino_evolution/visualize_agent.py` — Playback of a trained agent.
- `fitness_plot.png` — Recorded change in fitness.
- `PRJ3_REPORT.pdf` — Technical report.

## Run or reproduce

Enter `dino_evolution` and run `python -m pip install -r requirements.txt`. Train with `python run_evolution.py --generations 20 --population 30`, or open a graphical playback with `python visualize_agent.py`.

## Notes

The obstacle sequence is fixed for comparing algorithms. The package README lists controls for selection, crossover, mutation, and saving the best genome.
