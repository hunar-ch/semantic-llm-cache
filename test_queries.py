# queries in same group should hit except the first one(seed query)
# "standalone": True, queries in same group should not hit ideally

TEST_GROUPS = [
    {
        "topic": "India capital",
        "queries": [
            "What's the capital of India?",
            "What is the capital city of India?",
            "Tell me India's capital.",
        ]
    },
    {
        "topic": "Python list vs tuple",
        "queries": [
            "What's the difference between a list and a tuple in Python?",
            "How do lists differ from tuples in Python?",
            "list vs tuple python difference",
        ]
    },
    {
        "topic": "bread baking",
        "queries": [
            "How do I bake bread at home?",
            "What's a simple recipe for baking bread?",
        ]
    },
    {
        "topic": "exercise benefits",
        "queries": [
            "What are the health benefits of regular exercise?",
            "Why is exercising good for you?",
        ]
    },
    {
        "topic": "Python list operations",
        "queries": [
            "How do I add an item to a Python list?",
            "What's the syntax for appending to a list in Python?",
        ]
    },
    {
        "topic": "Python dict operations",
        "queries": [
            "How do I add a key to a Python dictionary?",
            "What's the syntax for adding a key-value pair to a dict?",
        ]
    },
    {
        "topic": "India geography",
        "queries": [
            "What countries border India?",
            "Which nations share a border with India?",
        ]
    },
    {
        "topic": "Indonesia capital",
        "queries": [
            "What's the capital of Indonesia?",
            "What is the capital city of Indonesia?",
        ]
    },
    {
        "topic": "exercise risks",
        "queries": [
            "What are the risks of overexercising?",
            "Can too much exercise be harmful?",
        ]
    },
    {
        "topic": "negation coffee",
        "standalone": True,
        "queries": [
            "Is coffee good for your health?",
            "Is coffee bad for your health?",
        ]
    },
    {
        "topic": "bread machine vs oven",
        "queries": [
            "Should I use a bread machine or bake in the oven?",
            "Bread machine vs oven, which is better?",
        ]
    },
    {
        "topic": "unit confusion trap",
        "standalone": True,
        "queries": [
            "How long does it take to boil an egg for 6 minutes?",
            "How long does it take to boil an egg for 12 minutes?",
        ]
    },
    {
        "topic": "entity swap trap",
        "standalone": True,
        "queries": [
            "What is the population of Tokyo?",
            "What is the population of Delhi?",
        ]
    },
    {
        "topic": "scope trap",
        "standalone": True,
        "queries": [
            "Recommend a good laptop for programming.",
            "What's the best laptop for programming under $500?",
        ]
    },
    {
        "topic": "tense/temporal trap",
        "standalone": True,
        "queries": [
            "Who is the current president of the United States?",
            "Who was the president of the United States in 2010?",
        ]
    },
    {
        "topic": "asymmetric relation trap",
        "standalone": True,
        "queries": [
            "How do I convert Celsius to Fahrenheit?",
            "How do I convert Fahrenheit to Celsius?",
        ]
    },
    {
        "topic": "how vs why trap",
        "standalone": True,
        "queries": [
            "How does a vaccine work?",
            "Why do we need vaccines?",
        ]
    },
    {
        "topic": "quantity threshold trap",
        "standalone": True,
        "queries": [
            "Is it okay to drink some alcohol occasionally?",
            "Is it dangerous to drink too much alcohol?",
        ]
    },
    {
        "topic": "unrelated singles",
        "standalone": True,
        "queries": [
            "What year did World War 2 end?",
            "Explain how photosynthesis works.",
            "What's the best way to learn guitar?",
            "How does a car engine work?",
        ]
    },
]