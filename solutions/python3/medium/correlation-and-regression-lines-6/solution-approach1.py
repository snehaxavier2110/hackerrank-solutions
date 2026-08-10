# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/correlation-and-regression-lines-6/problem?isFullScreen=true
# Problem     Correlation and Regression Lines - A Quick Recap #1
# Difficulty  Medium
# Subdomain   Statistics and Machine Learning
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-08-10, 11:34 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math as m
   
physics = [15.0,12.0,8.0,8.0,7.0,7.0,7.0,6.0,5.0,3.0]
history = [10.0,25.0,17.0,11.0,13.0,17.0,20.0,13.0,9.0,15.0]

mean_x = sum(physics)/len(physics)
mean_y = sum(history)/len(history)

cov = sum((a - mean_x) * (b - mean_y) for (a,b) in zip(physics,history)) / len(physics)
    
stdevX = (sum((a -  mean_x)**2 for a in physics)/len(physics))**0.5
stdevY = (sum((b -  mean_y)**2 for b in history)/len(history))**0.5    

result = round(cov/(stdevX*stdevY),3)
print(result)
