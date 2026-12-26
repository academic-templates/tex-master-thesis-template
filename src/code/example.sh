# reproduce the experiment
for SEED in 1 2 3; do
  ./analyze.sh --seed "$SEED" --output "results-$SEED.csv"
done
# then summarize the results
cat results-*.csv | sort | uniq -c
