total_seconds = 0
artists = {}

with open("C:/Users/antmi/Downloads/plays.txt", "r") as file:
    for line in file:
        parts = line.split("|")

        artist = parts[1].strip()
        seconds = int(parts[-1].strip())

        total_seconds += seconds

        if artist in artists:
            artists[artist] += seconds
        else:
            artists[artist] = seconds

total_minutes = total_seconds // 60

top_artist = max(artists, key=artists.get)
top_minutes = artists[top_artist] // 60


print("Minutes listened:", total_minutes)
print("Top artist:", top_artist + ",", top_minutes, "min")
