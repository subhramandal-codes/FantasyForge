import json


class StatisticsService:

    def __init__(self, syllable_file, names_file):

        self.syllable_file = syllable_file
        self.names_file = names_file


    
    def calculate_stats(self):

        with open(self.syllable_file, "r") as file:
            syllables = json.load(file)

        with open(self.names_file, "r") as file:
            generated_names = json.load(file)

        total_possible = (
            len(syllables["prefixes"])
            * len(syllables["middles"])
            * len(syllables["suffixes"])
        )

        used = len(generated_names)

        remaining = total_possible - used

        usage_percent = (used / total_possible) * 100

        return {
            "total_possible": total_possible,
            "used": used,
            "remaining": remaining,
            "usage_percent": round(usage_percent, 2)
        }
    
    def has_remaining_names(self):
        stats = self.calculate_stats()
        return stats["remaining"]>0