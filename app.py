import calculations as calc

height = calc.convert_height("5'5")
ibw = calc.ideal_body_weight("female", height)
abw = calc.adjusted_body_weight(180, ibw)

print(f"Ideal Body Weight: {ibw} lbs")
print(f"Adjusted Body Weight: {abw:.2f} lbs")
