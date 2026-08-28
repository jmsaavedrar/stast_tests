import matplotlib.pyplot as plt

# 1. Define sample data
categories = ['Curi', 'iDoc', 'S3Doc']
values = [0.880, 0.786, 0.874]

plt.figure(figsize=(8, 5))

# 2. Plot the bars in the foreground (zorder=2)
bars = plt.bar(categories, values, color='skyblue', edgecolor='black', zorder=2, label='mAP')

# 3. Extract the exact center X and top Y coordinates
x_coords = [bar.get_x() + bar.get_width() / 2 for bar in bars]
y_coords = [bar.get_height() for bar in bars]

max_y = max(y_coords)
for (i,j,h,o) in [(0,1, 0.1, 0),(1,2, 0.1, 0), (0,2, 0.3, 0.2)] :
    xs = [x_coords[i] - o, x_coords[i] - o , x_coords[j] + o, x_coords[j] + o ] 
    ss = (1 + h) * max_y
    ys = [y_coords[i],  ss, ss, y_coords[j]]  
    plt.text(x_coords[i], ss, "0 = 0.5")
    # 4. Plot horizontal and vertical connecting lines in the background (zorder=1)
    # where='mid' ensures the step changes exactly at the bar centers
    plt.step(xs, ys, where='mid',linestyle = 'dashed', color='crimson', linewidth=1, zorder=1, label='p-value')

    # 5. Add marker dots on top of the bars (optional, placed in foreground)
    plt.scatter(xs, ys, color='crimson', edgecolor='black', s=50, zorder=3)
    

# 6. Add labels, title, and styling
plt.xlabel('Categories', fontsize=12)
plt.ylabel('Values', fontsize=12)
plt.title('Bar Graph with Orthogonal (Step) Connecting Lines', fontsize=14, fontweight='bold')
plt.grid(axis='y', linestyle='--', alpha=0.5, zorder=0)
plt.legend()

# 7. Display the plot
plt.show()