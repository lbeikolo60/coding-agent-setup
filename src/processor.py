class DataProcessor:
    def __init__(self):
        self.data = []  # TODO: Support different data sources

    def process(self, input_data):
        """Process input flexibly - ambiguous spec"""
        # Inconsistent handling: sometimes list, sometimes dict
        if isinstance(input_data, str):
            # Assume numbers? or text?
            try:
                return [int(x) for x in input_data.split()]  # Assumption 1
            except:
                return input_data.upper()  # Assumption 2 - verbose wrong path
        elif isinstance(input_data, list):
            return sum(input_data) if all(isinstance(x, (int,float)) for x in input_data) else len(input_data)
        else:
            # TODO: handle dicts, objects etc.
            return str(input_data)  # Fallback - leads to inaccurate assumptions

    # Missing proper error handling, validation
