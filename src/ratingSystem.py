import sys

RED = "\033[91m"
GREEN = "\033[92m"
BLUE = "\033[94m"
RESET = "\033[0m"

test_dict = {
    'Garden of Earthly Delights': 302600,
    'The Mayor of Simpleton': 238066,
    'King for a Day': 218000,
    'Here Comes President Kill Again': 214893,
    'The Loving': 251306,
    'Poor Skeleton Steps Out': 207866,
    'One of the Millions': 282533,
    'Scarecrow People': 252560,
    'Merely a Man': 206933,
    'Cynical Days': 197666,
    'Across This Antheap': 291706,
    'Hold Me My Daddy': 227866,
    'Pink Thing': 228160,
    'Miniature Sun': 229506,
    'Chalkhills and Children': 299866
}

empty_dict = {
    'Garden of Earthly Delights': 0,
    'The Mayor of Simpleton': 0,
    'King for a Day': 0,
    'Here Comes President Kill Again': 0,
    'The Loving': 0,
    'Poor Skeleton Steps Out': 0
}

test_array = [
    {
        'title': 'Garden of Earthly Delights',
        'score': 65,
        'weighted_score': 5.389465538958884
    },
    {
        'title': 'The Mayor of Simpleton',
        'score': 87,
        'weighted_score': 5.675185304835394
    },
    {
        'title': 'King for a Day',
        'score': 54,
        'weighted_score': 3.2256234849064
    },
    {
        'title': 'Here Comes President Kill Again',
        'score': 89,
        'weighted_score': 5.24053582834159
    },
    {
        'title': 'The Loving',
        'score': 76,
        'weighted_score': 5.233351061658127
    },
    {
        'title': 'Poor Skeleton Steps Out',
        'score': 89,
        'weighted_score': 5.069170333580215
    },
    {
        'title': 'One of the Millions',
        'score': 56,
        'weighted_score': 4.335314685985335
    },
    {
        'title': 'Scarecrow People',
        'score': 76,
        'weighted_score': 5.259465130686799
    },
    {
        'title': 'Merely a Man',
        'score': 87,
        'weighted_score': 4.93301488110651
    },
    {
        'title': 'Cynical Days',
        'score': 76,
        'weighted_score': 4.116318635264241
    },
    {
        'title': 'Across This Antheap',
        'score': 65,
        'weighted_score': 5.195437655345473
    },
    {
        'title': 'Hold Me My Daddy',
        'score': 76,
        'weighted_score': 4.745222052063186
    },
    {
        'title': 'Pink Thing',
        'score': 76,
        'weighted_score': 4.751344489299572
    },
    {
        'title': 'Miniature Sun',
        'score': 89,
        'weighted_score': 5.596898995404062
    },
    {
        'title': 'Chalkhills and Children',
        'score': 78,
        'weighted_score': 6.408925869023575
    }
]


# -- MAIN LOOP -- #
def score_loop(tracklist: dict, mecil_scale: bool = True, show_details: bool = True, incomplete_durations: bool = False):
    manual_mode = False
    if incomplete_durations:
        answer = input("Would you like to enter manual duration insertion? [y/n]: ")
        if answer.strip().lower() == "y":
            manual_mode = True
    
    if manual_mode:
        print(f"Entering durations manually (Foramt: [{RED}H{RESET}:{BLUE}M{RESET}:{GREEN}S{RESET}])")
        for index, (track, duration) in enumerate(tracklist.items()):
            timecode = input(f"[{index + 1}/{len(tracklist)}] {track} : ")
            tracklist[track] = convert_timecode_to_ms(timecode)
    
    print("Entering scores manually")
    
    if mecil_scale:
        print("Mecil Scale (1-10) On")
        
    tracks: list = []
    album_length_ms = get_album_length(tracklist)
    
    for index, (track, duration) in enumerate(tracklist.items()):
        song: dict = {}
        score = int(input(f"[{index + 1}/{len(tracklist)}] {track}: "))
        
        if not mecil_scale:
            if score < 0:
                score =  0
            if score > 100:
                score = 100
            if score == None:
                score = 0
            
        else:
            if score < 0:
                score =  0
            if score > 10:
                score = 10
            if score == None:
                score = 0
            
            score = score * 10

        weighted_score = (duration/album_length_ms) * score
        song["title"] = track
        song["score"] = score
        song["weighted_score"] = weighted_score
        tracks.append(song)
    
    if show_details:
        get_album_details(tracks)
    album_score = get_album_score(tracks)
    
    print("-------------------------------")
    
    if album_score > 50:
        print(f"Final Score: {GREEN}{album_score}{RESET}")
    else:
        print(f"Final Score: {RED}{album_score}{RESET}")


def manual_score_loop(mecil_scale: bool = True, show_details: bool = True):
    tracklist: list = [] # stores a list of song dictionary
    while True:
        song: dict = {} # stores individual song data e.g. ["0:5:23, 231110"]
        # getting lengths
        timecode: str = input(f"Enter the length of the song \nForamt: [{RED}H{RESET}:{BLUE}M{RESET}:{GREEN}S{RESET}]: ")
        length = convert_timecode_to_ms(timecode)

        # ceheck if length format is valid (based on convert_timecode_to_ms returning -1 or not)            
        if length == -1:
            print("Wrong format. Retrying song input")
            continue

        
        # getting scores
        score: int = input("Enter the score of the song: ") 
        # check if score is a number
        if not is_answer_number(score):
            print("Retrying song input")
            continue

        # convert score from str to int
        score = int(score)

        # check if score is out of bounds
        if is_score_out_of_bounds(score, mecil_scale):
            print("Score is out of bounds. Retrying song input.")
            continue

        # append to song list
        song[length] = score
        # append to the main tracklist list
        tracklist.append(song)

        # ask to finish the loop
        ext = input("Finish? [y/n]: ")
        if ext.strip().lower() == "y":
            break

    final_score: int = get_tracklist_score(tracklist, mecil_scale)

    if show_details:
        print(tracklist)

        print("-------------------------------")
        if final_score > 50:
            print(f"Final Score: {GREEN}{final_score}{RESET}")
        else:
            print(f"Final Score: {RED}{final_score}{RESET}")
        return
    
    print("-------------------------------")

    if final_score > 50:
        print(f"Final Score: {GREEN}{final_score}{RESET}")
    else:
        print(f"Final Score: {RED}{final_score}{RESET}")
    return

# -- HELPERS -- #
def get_album_length(tracklist: dict) -> int:
    album_length_ms: int = 0
    
    try:
        for duration in tracklist.values():
            album_length_ms += duration
        if album_length_ms == 0:
            raise ValueError("Album length cannot be 0")
    except ValueError as e:
        print(f"Error : {e}")
        sys.exit(1)
        
    return album_length_ms

def get_album_score(tracks: list[dict]) -> int:
    total_score: float = 0
    for track in tracks:
        total_score += track.get("weighted_score")
    total_score = int(total_score)
    return total_score

def get_album_details(tracks: list[dict]):
    for track in tracks:
        title = track.get("title")
        score = track.get("score")
        print(f"{title} : {BLUE}{score}{RESET}")

def convert_timecode_to_ms(timecode: str) -> int:
    # returns -1 when an index out of bounds exception occurs
    try:
        timecode = timecode.strip().lower()

        if timecode.count(":") == 2:
            split_timecode: list[str] = timecode.split(":", 2)
            
            hour = int(split_timecode[0])
            minute = int(split_timecode[1])
            second = int(split_timecode[2])
            
            hour = hour * 60 * 60
            minute = minute * 60
            
            total_time_s = hour + minute + second
            total_time_ms = total_time_s * 1000

        elif timecode.count(":") == 1:
            split_timecode: list[str] = timecode.split(":", 2)
                        
            minute = int(split_timecode[0])
            second = int(split_timecode[1])
            
            minute = minute * 60
            
            total_time_s = minute + second
            total_time_ms = total_time_s * 1000

        else:
            raise IndexError

    except IndexError:
        return -1
    except ValueError:
        return -1
    
    return(total_time_ms)

def is_answer_number(answer: str) -> bool:
    try:
        float(answer)
        return True
    except ValueError:
        print("The input was not a number!")
        return False

def is_score_out_of_bounds(score: int, mecil_scale: bool = False) -> bool:
    if mecil_scale:
        if score < 0 or score > 10:
            return True
    else:
        if score < 0 or score > 100:
            return True

def get_tracklist_score(tracklist: list, mecil_scale: bool = False) -> int:
    # formula is: 
    # length/album length * score

    # get length of album
    album_length: int = 0
    for song in tracklist:
        song_length = next(iter(song))
        album_length += song_length

    # calculate total score
    total_score: int = 0
    for song in tracklist:
        # calculating the weight
        song_length = next(iter(song))
        weight: int = song_length / album_length

        # calculating the weighted score
        song_score: int = next(iter(song.values()))
        weighted_score: int = weight * song_score

        # summing the weighted score
        total_score += weighted_score

    # calculate average score
    if not mecil_scale:
        return int(total_score)
    return int(total_score * 10)