import time



starttime = time.time()



current_time =  time.time() - starttime





voiceCommand = ["hours", 2]

voiceCommand2 = ["hours", 2, "minutes", 6]

def convertion(voice_command):

    currTime = 0
    secAdder = 0

    timeTable = { "minute": 60, "minutes": 60, "hour": 3600, "hours": 3600}

    if voice_command[0] in timeTable:

        if len(voice_command) >= 4:
            currTime = timeTable[voice_command[0]]
            secAdder = timeTable[voice_command[2]]
            return (currTime * voice_command[1]) + (secAdder * voice_command[3])

        elif len(voice_command) == 2:

            currTime = timeTable[voice_command[0]]

            return currTime * voice_command[1]
    else:
        return currTime + voice_command[1]






Aint = 7150 // 3600
Bint = (7150 - 3600) // 60

vol = 7150 - (Bint * 60 + 3600)

def apicon(num):


    hint = num // 3600
    mint = (num - (hint * 3600)) // 60
    sint = num - ((hint * 3600) + (mint * 60))
    timeFormat = {"hour": hint, "minutes": mint, "seconds": int(sint)}

    return timeFormat





print(convertion(voiceCommand2))
print(apicon(convertion(voiceCommand2)))

tellTime = convertion(voiceCommand2)

while current_time <= convertion(voiceCommand2):
    tellTime = convertion(voiceCommand2)
    current_time = time.time() - starttime
    print(current_time)
    print(f"{apicon(tellTime - current_time)["hour"]} hours, {apicon(tellTime - current_time)["minutes"]},minutes and {apicon(tellTime - current_time)["seconds"]} seconds left on the timer")

    time.sleep(0.5)