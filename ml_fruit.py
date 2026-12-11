import math
# Training examples: (weight in grams, width in cm) and the label
train = [
    ((150, 7.0), "apple"), ((170, 7.4), "apple"), ((140, 6.8), "apple"),
    ((110, 4.0), "banana"), ((120, 3.8), "banana"), ((105, 4.2), "banana"),
]
def predict(item):
    """Copy the label of the closest training example."""
    nearest = min(train, key=lambda example: math.dist(example[0], item))
    return nearest[1]
# Test examples the model has not seen
test = [((160, 7.2), "apple"), ((115, 3.9), "banana"), ((135, 4.1), "banana")]
correct = 0
for features, real in test:
    guess = predict(features)
    correct += guess == real
    print(features, "guess:", guess, "| real:", real)
print("Score:", correct, "of", len(test))
