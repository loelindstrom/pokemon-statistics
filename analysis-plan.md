1. Load Data
   - Retrieve hp, attack, defense, speed for each Pokémon.
2. Standardize Stats
   - Subtract mean and divide by standard deviation for each stat.
3. Compute Correlation Matrix
   - Calculate how each pair of stats co-varies.
4. Run Factor Analysis or PCA
   - Extract 1 latent factor (Powerfulness).
   - Get factor loadings (how each stat relates to the factor).
   - Get explained variance of the factor.
5. Evaluate Model Fit
   - Check how much of the total variance the first factor explains.
6. Interpret Results
   - High positive loadings across stats → strong general trait.
   - Visualize with barplots, scree plots, or factor score scatterplots.
7. Assess Hypotheses
   - Compare explained variance to a threshold to evaluate H₀ vs. H₁.
