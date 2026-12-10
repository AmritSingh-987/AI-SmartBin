# Reconstructed example vocabulary, not the original production list.
ITEMS = [
 ("plastic food packaging", "plastic", "plastic packaging"),
 ("plastic water bottle", "plastic", "check deposit or packaging"),
 ("aluminium beverage can", "metal", "check deposit or metal"),
 ("metal food can", "metal", "metal"),
 ("glass food jar", "glass", "glass packaging"),
 ("cardboard packaging box", "cardboard", "cardboard"),
 ("banana peel", "organic", "biowaste"),
 ("apple core", "organic", "biowaste"),
 ("used tissue", "paper", "mixed waste"),
 ("reusable cup", "unknown", "unsorted"),
 ("battery", "unknown", "special collection"),
 ("electronic device", "unknown", "special collection"),
]
CATEGORIES = {item[2] for item in ITEMS} | {"unsorted"}
def classify(index):
    name, material, category = ITEMS[index]
    return dict(object=name, material=material, category=category)
