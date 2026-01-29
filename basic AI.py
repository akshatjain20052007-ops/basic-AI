import math
import random
import time

def sub(x,y):
    return x-y
def add(x,y):
    return x+y
def product(x,y):
    return x*y
def div(x,y):
    return x/y

def uc():
    user = input('Choose : "Rock","Paper","Scissor": ').strip().lower()
    if user in ['rock', 'paper', 'scissor']:
        print('You chose: ', user)
    else:
        print('Invalid input, try again.')
        return uc()

def cc():
    computer = random.choice(['rock', 'paper', 'scissor'])
    print('Computer chose: ', computer)

def winner(user, comp):
    user = uc()
    comp = cc()
    if user == comp:
        print('It is a tie.')
    elif (user == 'rock' and comp == 'paper') or (user == 'paper' and comp == 'scissor') or (user == 'scissor' and comp == 'rock'):
        print('Computer wins')
    else:
        print('You win')

    #__name__
print("Welcome to S-AI, primary interface...")
hour = int(time.strftime('%H'))
name = input("Enter your name : ")
if hour>0 and hour<12:
    print(f'Good Morning {name}. Choose the options given :')
elif hour>=12 and hour<=17:
    print(f'Good Afternoon {name}. Choose the options given :')
elif hour>17 and hour<=23:
    print(f'Good Evening {name}. Choose the options given :')
print("A1 for basic algebric calculations.")
print("A2 for calculating factorial of a number.")
print("B for creating a table of a number.")
print("C for competative examinations.")
print("D for astronomical calender of the year.")
print("E for a science quiz.")
print("F for a rock, paper, scissor round.")
print("G for a to do list")
print("H for a 3x3 matrix multiplication")
print("Type exit to exit the interface.")
while True:
    op1 = input("Enter A1,A2,B,C,D,E,F,G,H and exit only: ").strip().lower()
    if op1 == 'a1':
        print('To exit, type "exit" in operation')
        result = 0
        while True:
            x = int(input('Enter number: '))
            operation = input('Enter only +,-,x(*),/: ')
            y = int(input('Enter number: '))
            if operation == '+':
                result = add(x,y)
                print(result) 
            elif operation == '-':
                result = sub(x,y)
                print(result)
            elif operation == 'x' or operation == '*':
                result = product(x,y)
                print(result)
            elif operation == '/':
                if y == 0:
                    print('ZeroDivisionError')
                else:
                    result = div(x,y)
                    print(result) 
            elif operation == 'exit' or operation == "Exit":
                break
            else:
                print('Invalid input')
    elif op1=='a2':
        a = int(input("Enter number to calculate factorial: "))
        print(math.factorial(a))
    elif op1 == 'b':
        var = int(input("Enter the number to create table: "))
        for i in range(1,11):
            print(var,'x',i,'=',var*i)
    elif op1=='c':
        stream = input("What is your stream on regards of PCM, PCB, Commerce, Arts ? ")
        if stream == 'PCM' or stream == 'pcm':
            pcm_name = input("What is your career in the stream? a) Engineering or b) Scientific research or c) Architectures? : ")
            if pcm_name == 'a' or pcm_name == 'A':
                print("Engineering is a discipline being known since late 20th century till now. It is said to have a wide scope for future aspirants." , end='')
                print("Engineering is a subject that deals with the intersections scientific principles and constructive works. To apply for engineering course, one must pursue B.Tech as Bachelors' degree and M.Tech for Masters. The popular branches of engineering are as follows.")
                print("1: Mechanical Engineering")
                print("2: Civil Engineering")
                print("3: Electrical Engineering")
                print("4: Electronics and Communication Engineering")
                print("5: Computer Science Engineering")
                print("6: Aerospace Engineering")
                print("7: Marine Engineering")
                print("8: AI and Machine Learning")
                print("9: Metallurgical and Industrial Engineering")
                print("10: Agricultural Engineering")
                print("")
                print("To take the course of engineering, you need to appear in competative exams such as: ")
                print("1. IIT-JEE")
                print("2. VITEEE")
                print("3. BITSAT")
                print("4. SRMJEEE")
                print("5. COMEDK")
                print("6. UGEEE")
                print("7. WBJEE and more")
            elif pcm_name == "b" or pcm_name == "B":
                print("Researches in the field of science creates this stream. The degree regarding it is B.Sc for Bachelors and M.Sc for Masters.", end='')
                print("There are very less competative exams for the 4 year program")
                print("IIT-JAM")
                print("CUET")
                print("B.Sc courses are generally theoritical courses whereas B.Tech courses focuses on practical skills and application.")
            elif pcm_name == "c" or pcm_name == "C":
                print("Architecture is the art and science of designing and building structures, encompassing both the process and the product of creating buildings, open areas, and other artificial constructions, often with an eye towards aesthetic effect. ")
                print("Competative exams for B.Arch are: ")
                print("NATA")
                print("JEE Mains, paper 2")
            else:
                print("Type either 'a', 'b', 'c'. ")
        elif stream == 'pcb' or stream == "PCB":
            print("Opting PCB as stream will help you persue becoming a doctor or surgeon or pharmacist and more.. The degrees for medical are MBBS, AHD, BDS, M.Sc etc.")
            print("The competative exams for PCB students to join colleges like AIIMS are:")
            print("1. NEET PG")
            print("2. NEET")
            print("3. FMGE")
            print("4. AIIMS PG")
            print("5. CMC Vellore and more")
        elif stream == 'Commerce' or stream == 'commerce':
            print("Commerce, in its simplest form, is the exchange of goods and services between individuals, businesses, or nations, typically involving monetary transactions.")
            print("For students pursuing commerce, popular degree options include Bachelor of Commerce (B.Com), Bachelor of Business Administration (BBA), Chartered Accountancy (CA), Company Secretary (CS), Cost and Management Accountant (CMA). ")
            print("Competative exams for students pursuing the mentioned degree are: ")
            print("1. CUET")
            print("2. ACET")
            print("3. NPAT")
            print("4. CLAT")
            print("5. CAT amd more")
        elif stream == 'arts' or stream == 'Arts':
            print("Arts students have degrees like BA or MA, they can also opt for BCA. Generally students go for competition for government jobs and civil services.")
            print("Popular exams include UPSC, MPPSC and CUET")
        else:
            print("There is no information for such kind of courses here.")
    elif op1 == 'D' or op1=='d':
        month = input("Write the name of month or month number : ")
        if month == 'January' or month == 'january' or month == 'Jan' or month == 'jan' or  month == '1':
            print('''January 3, 4 - Quadrantids Meteor Shower. The Quadrantids is an above average shower, with up to 40 meteors per hour at its peak. \nJanuary 10 - Venus at Greatest Eastern Elongation.''')
            print("")
            print("The planet Venus reaches greatest eastern elongation of 47.2 degrees from the Sun. This is the best time to view Venus since it will be at its highest point above the horizon in the evening sky. Look for the bright planet in the western sky after sunset.")
            print("January 13 - Full Moon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated.")
            print("January 16 - Mars at Opposition. The red planet will be at its closest approach to Earth and its face will be fully illuminated by the Sun. It will be brighter than any other time of the year and will be visible all night long")
            print("January 29 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky.")
        elif month == 'February' or month == 'february' or month == 'Feb' or month == 'feb' or  month == '2':
            print("February 12 - Full Moon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 13:55 UTC.")  
            print("February 28 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 00:46 UTC.")
        elif month == 'March' or month == 'march' or month == 'mar' or month == 'Mar' or  month == '3':
            print("March 8 - Mercury at Greatest Eastern Elongation. The planet Mercury reaches greatest eastern elongation of 18.2 degrees from the Sun.")
            print("March 14 - Full Moon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 06:56 UTC.")
            print("March 14 - Total Lunar Eclipse. A total lunar eclipse occurs when the Moon passes completely through the Earth's dark shadow, or umbra.")
            print("During this type of eclipse, the Moon will gradually get darker and then take on a rusty or blood red color.")
            print("March 20 - March Equinox. The March equinox occurs at 08:58 UTC. The Sun will shine directly on the equator and there will be nearly equal amounts of day and night throughout the world.")
            print("March 29 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 11:00 UTC.")
            print("March 29 - Partial Solar Eclipse. A partial solar eclipse occurs when the Moon covers only a part of the Sun, sometimes resembling a bite taken out of a cookie.", end='')
            print("A partial solar eclipse can only be safely observed with a special solar filter or by looking at the Sun's reflection. This partial eclipse will be visible throughout Greenland and most of northern Europe and northern Russia. It will be best seen from Canada with 93% coverage.")
        elif month == 'april' or month == 'April' or month == 'Apr' or month == 'apr' or  month == '4':
            print("April 13 - Full Moon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 00:24 UTC.", end='')
            print("This full moon was known by early Native American tribes as the Pink Moon because it marked the appearance of the moss pink, or wild ground phlox, which is one of the first spring flowers.")
            print("April 21 - Mercury at Greatest Western Elongation. The planet Mercury reaches greatest western elongation of 27.4 degrees from the Sun.", end='')
            print("This is the best time to view Mercury since it will be at its highest point above the horizon in the morning sky. Look for the planet low in the eastern sky just before sunrise.")
            print("April 22, 23 - Lyrids Meteor Shower. The Lyrids is an average shower, usually producing about 20 meteors per hour at its peak. It is produced by dust particles left behind by comet C/1861 G1 Thatcher, which was discovered in 1861.")
            print('April 27 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 19:32 UTC. This is the best time of the month to observe faint objects such as galaxies and star clusters because there is no moonlight to interfere.')
        elif month == 'May' or month == 'may' or  month == '5':
            print('May 6, 7 - Eta Aquarids Meteor Shower. The Eta Aquarids is an above average shower, capable of producing up to 60 meteors per hour at its peak. Most of the activity is seen in the Southern Hemisphere. In the Northern Hemisphere, the rate can reach about 30 meteors per hour.')
            print("May 12 - Full Moon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 16:57 UTC.", end='')
            print('This full moon was known by early Native American tribes as the Flower Moon because this was the time of year when spring flowers appeared in abundance. This moon has also been known as the Corn Planting Moon and the Milk Moon.')
            print("May 27 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 03:04 UTC. This is the best time of the month to observe faint objects such as galaxies and star clusters because there is no moonlight to interfere.")
            print("May 31 - Venus at Greatest Western Elongation. The planet Venus reaches greatest eastern elongation of 45.9 degrees from the Sun. This is the best time to view Venus since it will be at its highest point above the horizon in the morning sky. Look for the bright planet in the eastern sky before sunrise.")
        elif month == 'June' or month == 'june' or  month == '6' or month == 'jun' or month == 'Jun':
            print("June 11 - Full Moon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 07:45 UTC.")
            print("June 21 - June Solstice. The June solstice occurs at 02:40 UTC. The North Pole of the earth will be tilted toward the Sun, which will have reached its northernmost position in the sky and will be directly over the Tropic of Cancer at 23.44 degrees north latitude. ")
            print("June 25 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 10:33 UTC. This is the best time of the month to observe faint objects such as galaxies and star clusters because there is no moonlight to interfere.")
        elif month == 'July' or month == 'july' or  month == '7' or month == 'jul' or month == 'Jul':
            print('July 4 - Mercury at Greatest Eastern Elongation. The planet Mercury reaches greatest eastern elongation of 25.9 degrees from the Sun. This is the best time to view Mercury since it will be at its highest point above the horizon in the evening sky. Look for the planet low in the western sky just after sunset.')
            print("July 10 - Full Moon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 20:38 UTC.")
            print("July 24 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 19:13 UTC.")
            print("July 28, 29 - Delta Aquarids Meteor Shower. The Delta Aquarids is an average shower that can produce up to 20 meteors per hour at its peak. ", end='')
            print('It is produced by debris left behind by comets Marsden and Kracht. The shower runs annually from July 12 to August 23. It peaks this year on the night of July 28 and morning of July 29')
        elif month=='Aug' or month=='aug' or month=='August' or month=='august' or month=='8':
            print("August 9 - Full Moon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 07:56 UTC.")
            print("August 12, 13 - Perseids Meteor Shower. The Perseids is one of the best meteor showers to observe, producing up to 60 meteors per hour at its peak. It is produced by comet Swift-Tuttle, which was discovered in 1862. ")
            print("August 19 - Mercury at Greatest Western Elongation. The planet Mercury reaches greatest western elongation of 18.6 degrees from the Sun. ", end='')
            print("This is the best time to view Mercury since it will be at its highest point above the horizon in the morning sky. Look for the planet low in the eastern sky just before sunrise.")
            print("August 23 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 06:08 UTC. This is the best time of the month to observe faint objects such as galaxies and star clusters because there is no moonlight to interfere.")
        elif month=='September' or month=='september' or month=='sept' or month=='Sept' or month=='9':
            print('September 7 - Full Moon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 18:10 UTC')
            print("September 7 - Total Lunar Eclipse. A total lunar eclipse occurs when the Moon passes completely through the Earth's dark shadow, or umbra. During this type of eclipse, the Moon will gradually get darker and then take on a rusty or blood red color.")
            print('September 21 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 19:55 UTC. ')
            print("September 21 - Partial Solar Eclipse. A partial solar eclipse occurs when the Moon covers only a part of the Sun, sometimes resembling a bite taken out of a cookie. A partial solar eclipse can only be safely observed with a special solar filter or by looking at the Sun's reflection. ")
            print("September 21 - Saturn at Opposition. The ringed planet will be at its closest approach to Earth and its face will be fully illuminated by the Sun. It will be brighter than any other time of the year and will be visible all night long.")
            print('September 22 - September Equinox. The September equinox occurs at 18:17 UTC. The Sun will shine directly on the equator and there will be nearly equal amounts of day and night throughout the world.')
            print("September 23 - Neptune at Opposition. The blue giant planet will be at its closest approach to Earth and its face will be fully illuminated by the Sun. It will be brighter than any other time of the year and will be visible all night long.")
        elif month=='october' or month=='October' or month=='Oct' or month=='oct' or month=='10':
            print("October 7 - Full Moon, Supermoon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 03:49 UTC. ")
            print("October 7 - Draconids Meteor Shower. The Draconids is a minor meteor shower producing only about 10 meteors per hour. It is produced by dust grains left behind by comet 21P Giacobini-Zinner, which was first discovered in 1900.")
            print("October 21 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 12:26 UTC")         
            print("October 21, 22 - Orionids Meteor Shower. The Orionids is an average shower producing up to 20 meteors per hour at its peak. It is produced by dust grains left behind by comet Halley, which has been known and observed since ancient times. The shower runs annually from October 2 to November 7.")   
            print("October 29 - Mercury at Greatest Eastern Elongation. The planet Mercury reaches greatest eastern elongation of 23.9 degrees from the Sun.")
        elif month=='november' or month=='November' or month=='Nov' or month=='nov' or month=='11':
            print("November 4, 5 - Taurids Meteor Shower. The Taurids is a long-running minor meteor shower producing only about 5-10 meteors per hour. ", end='')
            print("It is unusual in that it consists of two separate streams. The first is produced by dust grains left behind by Asteroid 2004 TG10. The second stream is produced by debris left behind by Comet 2P Encke. The shower runs annually from September 7 to December 10.")
            print("November 5 - Full Moon, Supermoon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated.")
            print("November 17, 18 - Leonids Meteor Shower. The Leonids is an average shower, producing up to 15 meteors per hour at its peak.")
            print("November 20 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 06:49 UTC.", end='')
            print('This is the best time of the month to observe faint objects such as galaxies and star clusters because there is no moonlight to interfere.')
            print("November 21 - Uranus at Opposition. The blue-green planet will be at its closest approach to Earth and its face will be fully illuminated by the Sun. It will be brighter than any other time of the year and will be visible all night long.")
        elif month=='December' or month=='december' or month=='Dec' or month=='dec' or month=='12':
            print('December 4 - Full Moon, Supermoon. The Moon will be located on the opposite side of the Earth as the Sun and its face will be will be fully illuminated. This phase occurs at 23:15 UTC.')
            print("December 7 - Mercury at Greatest Western Elongation. The planet Mercury reaches greatest western elongation of 20.7 degrees from the Sun.")
            print("December 13, 14 - Geminids Meteor Shower. The Geminids is the king of the meteor showers. It is considered by many to be the best shower in the heavens, producing up to 120 multicolored meteors per hour at its peak.")
            print("December 20 - New Moon. The Moon will located on the same side of the Earth as the Sun and will not be visible in the night sky. This phase occurs at 01:45 UTC.")
            print('December 21 - December Solstice. The December solstice occurs at 15:02 UTC. The South Pole of the earth will be tilted toward the Sun, which will have reached its southernmost position in the sky and will be directly over the Tropic of Capricorn at 23.44 degrees south latitude. ')
            print("December 21, 22 - Ursids Meteor Shower. The Ursids is a minor meteor shower producing about 5-10 meteors per hour. It is produced by dust grains left behind by comet Tuttle, which was first discovered in 1790. ")
        else:
            print("Type either month or month number only.")
    elif op1 == 'e':
        marks = 0
        print("Welcome to the quiz section. The following questions will be asked in MCQ form. Answer a,b,c,d. +4 for correct option and -1 for incorrect. Input apart from a,b,c,d will be considered as leaving the question.")
        print('')
        print("Q1: Which of the following quantities has the same units as work?")
        print("A) Power")
        print("B) Momentum")
        print("C) Energy ")
        print("D) Force")
        ans1 = input("Answer: ")
        if ans1 == 'c' or ans1 == 'C':
            marks = marks +4
        elif ans1 == 'a' or ans1 == 'b' or ans1 == 'd' or ans1 =='A' or ans1 =='B' or ans1 =='D':
            marks = marks -1
        else:
            print("Invalid input")
        print('Q2: Which of the following compounds has sp³ hybridization on the central atom?')
        print("A) CO₂")
        print("B) NH₃")
        print("C) CH₄")
        print('D) SO₂')
        ans2 = input("Answer: ")
        if ans2 == 'C' or ans2 == 'c':
            marks = marks + 4
        elif ans2 == 'a' or ans2 == 'A' or ans2 == 'b' or ans2 == 'B' or ans2 == 'd' or ans2 == 'D':
            marks = marks -1
        else:
            print('Invalid input')
        print('Q3: A particle moves in a circular path with constant speed. What is the direction of its acceleration?')
        print('A) Tangential to the path')
        print('B) Away from the center')
        print('C) Along velocity')
        print('D) Towards the centre')
        ans3 = input("Answer: ")
        if ans3 == 'D' or ans3 == 'd':
            marks = marks + 4
        elif ans3 == 'a' or ans3 == 'A' or ans3 == 'B' or ans3 == 'c' or ans3 == 'b' or ans3 == 'C':
            marks = marks -1
        else:
            print('Invalid input')
        print('Q4: In a photoelectric experiment, increasing the intensity of light increases:')
        print("A) Work function")
        print("B) Number of emitted electrons")
        print("C) Kinetic energy of electrons")
        print("D) Threshold frequency")
        ans4 = input("Answer: ")
        if ans4 == 'b' or ans4 == 'B':
            marks += 4
        elif ans4 == 'a' or ans4 == 'A' or ans4 == 'c' or ans4 == 'C' or ans4 == 'd' or ans4 == 'D':
            marks -=1
        else:
            print('Invalid input')
        print("Q5: The most stable oxidation state of iron in aqueous solution is:")
        print('A) +3')
        print('B) +1')
        print('C) +2')
        print('D) +4')
        ans5 = input("Answer: ")
        if ans5 == 'a' or ans5 == 'A':
            marks += 4
        elif ans5 == 'b' or ans5 == 'B' or ans5 == 'c' or ans5 == 'C' or ans5 == 'd' or ans5 == 'D':
            marks -=1
        else:
            print('Invalid input')
        print('Q6: The escape velocity on Earth is approximately:')
        print('A) 5.6 km/s')
        print('B) 11.2 km/s')
        print('C) 9.8 km/s')
        print('D) 3 km/s')
        ans6 = input("Answer: ")
        if ans6 == 'b' or ans6 == 'B':
            marks += 4
        elif ans6 == 'a' or ans6 == 'A' or ans6 == 'c' or ans6 == 'C' or ans6 == 'd' or ans6 == 'D':
            marks -=1
        else:
            print('Invalid input')
        print('Q7: Which of the following is not a unit of pressure?')
        print('A) Pascal')
        print('B) N/m²')
        print('C) Torr')
        print('D) Watt')
        ans7 = input("Answer: ")
        if ans7 == 'd' or ans7 == 'D':
            marks += 4
        elif ans7 == 'a' or ans7 == 'A' or ans7 == 'b' or ans7 == 'B' or ans7 == 'c' or ans7 == 'C':
            marks -= 1
        else:
            print("Invalid input")
        print('Q8: Which type of bond is found in NaCl?')
        print('A) Covalent')
        print('B) Metallic')
        print('C) Hydrogen')
        print('D) Ionic')
        ans8 = input("Answer: ")
        if ans8 == 'd' or ans8 == 'D':
            marks += 4
        elif ans8 == 'a' or ans8 == 'A' or ans8 == 'b' or ans8 =='c' or ans8 == 'B' or ans8 == 'C':
            marks -=1
        else:
            print('Invalid input')
        print('Q9: Which of the following is not a colligative property?')
        print('A) Elevation in boiling point')
        print('B) Refractive Index')
        print('C) Depression in freezing point')
        print('D) Vapour pressure lowering')
        ans9 = input('Answer: ')
        if ans9 == 'b' or ans9 == 'B':
            marks += 4
        elif ans9 == 'c' or ans9 == 'C' or ans9 == 'a' or ans9 =='A' or ans9 =='d' or ans9 =='D':
            marks -=1
        else:
            print('Invalid input')
        print('Q10: Which law states that the net electric flux through a closed surface is proportional to the enclosed charge?')
        print('A) Ampere’s Law')
        print('B) Gauss’s Law')
        print('C) Faraday’s Law')
        print('D) Coulomb’s Law')
        ans10 = input('Answer: ')
        if ans10 == 'b' or ans10 == 'B':
            marks += 4
        elif ans10 == 'c' or ans10 == 'C' or ans10 == 'a' or ans10 =='A' or ans10 =='d' or ans10 =='D':
            marks -=1
        else:
            print('Invalid input')
        print('Q11: Which of the following particles has the least penetrating power?')
        print('A) Alpha particles')
        print('B) Beta particles')
        print('C) Gamma rays')
        print('D) Neutrons')
        ans11 = input('Answer: ')
        if ans11 == 'a' or ans11 == 'A':
            marks += 4
        elif ans11 == 'b' or ans11 == 'B' or ans11 == 'c' or ans11 == 'C' or ans11 == 'd' or ans11 == 'D':
            marks -=1
        else:
            print('Invalid input')
        print("Q12: Which quantum number determines the shape of an orbital?")
        print("A) Principal (n)")
        print("B) Azimuthal (l)")
        print("C) Magnetic (m)")
        print("D) Spin (s)")
        ans12 = input("Answer: ")
        if ans12 == 'b' or ans12 == 'B':
            marks += 4
        elif ans12 == 'c' or ans12 == 'C' or ans12 == 'a' or ans12 =='A' or ans12 =='d' or ans12 =='D':
            marks -=1
        else:
            print('Invalid input')
        print('Q13: According to the first law of thermodynamics. If 200 J of heat is added and the system does 50 J of work, what is ΔU?')
        print('A) 250 J')
        print('B) 150 J')
        print('C) 100 J')
        print('D) 50 J')
        ans13 = input('Answer: ')
        if ans13 == 'b' or ans13 == 'B':
            marks += 4
        elif ans13 == 'c' or ans13 == 'C' or ans13 == 'a' or ans13 =='A' or ans13 =='d' or ans13 =='D':
            marks -=1
        else:
            print('Invalid input')
        print("Q14: In special relativity, as an object approaches the speed of light, its mass:")
        print('A) Decreases')
        print('B) Remains constant')
        print('C) Increases')
        print('D) Becomes zero')
        ans14 = input('Answer: ')
        if ans14 == 'c' or ans14 == 'C':
            marks = marks +4
        elif ans14 == 'a' or ans14 == 'b' or ans14 == 'd' or ans14 =='A' or ans14=='B' or ans14 =='D':
            marks = marks -1
        else:
            print("Invalid input")
        print("Q15: What is the pH of a solution with [H⁺] = 1 × 10⁻⁴ M?")
        print('A) 4')
        print('B) 10')
        print('C) 7')
        print('D) 6')
        ans15 = input('Answer: ')
        if ans15 == 'a' or ans15 == 'A':
            marks += 4
        elif ans15 == 'b' or ans15 == 'B' or ans15 == 'c' or ans15 == 'C' or ans15 == 'd' or ans15 == 'D':
            marks -=1
        else:
            print('Invalid input')
        print('Q16: Which of the following species violates the octet rule?')
        print('A) CO₂')
        print('B) BF₃')
        print('C) NH₃')
        print('D) H₂O')
        ans16 = input('Answer: ')
        if ans16 == 'b' or ans16 == 'B':
            marks += 4
        elif ans16 == 'c' or ans16 == 'C' or ans16 == 'a' or ans16 =='A' or ans16 =='d' or ans16 =='D':
            marks -=1
        else:
            print('Invalid input')
        print('Q17: Which of the following quantities is not conserved in an inelastic collision?')
        print('A) Total momentum')
        print('B) Total energy')
        print('C) Mass')
        print('D) Kinetic energy')
        ans17 = input('Answer: ')
        if ans17 == 'd' or ans17 == 'D':
            marks += 4
        elif ans17 == 'a' or ans17 == 'A' or ans17 == 'b' or ans17 == 'B' or ans17 == 'c' or ans17 == 'C':
            marks -= 1
        else:
            print("Invalid input")
        print('Q18: Which molecule has zero dipole moment?')
        print('A) CO₂')
        print('B) NH₃')
        print('C) H₂O')
        print('D) CHCl₃')
        ans18 = input('Answer: ')
        if ans18 == 'a' or ans18 == 'A':
            marks += 4
        elif ans18 == 'b' or ans18 == 'B' or ans18 == 'c' or ans18 == 'C' or ans18 == 'd' or ans18 == 'D':
            marks -=1
        else:
            print('Invalid input')
        print('Q19: Which of the following compounds will have the highest boiling point?')
        print('A) CH₃CH₂OH')
        print('B) CH₃OCH₃')
        print('C) CH₄')
        print('D) CH₃CH₂CH₃')
        ans19 = input('Answer: ')
        if ans19 == 'a' or ans19 == 'A':
            marks += 4
        elif ans19 == 'b' or ans19 == 'B' or ans19 == 'c' or ans19 == 'C' or ans19 == 'd' or ans19 == 'D':
            marks -=1
        else:
            print('Invalid input')
        print('Q20: In a Young’s double-slit experiment, the slit separation is halved while keeping the wavelength and distance to the screen constant. What happens to the fringe spacing?')
        print('A) Halved')
        print('B) Doubled')
        print('C) Unchanged')
        print('D) Zero')
        ans20 = input('Answer: ')
        if ans20 == 'b' or ans20 == 'B':
            marks += 4
        elif ans20 == 'c' or ans20 == 'C' or ans20 == 'a' or ans20 =='A' or ans20 =='d' or ans20 =='D':
            marks -=1
        else:
            print('Invalid input')
        print('Q21: For a reversible reaction, if ΔH > 0 and ΔS > 0, under what condition will the reaction be spontaneous?')
        print('A) Always')
        print('B) Never')
        print('C) At low temperatures')
        print('D) At high temperatures')
        ans21 = input('Answer: ')
        if ans21 == 'd' or ans21 == 'D':
            marks += 4
        elif ans21 == 'a' or ans21 == 'A' or ans21 == 'b' or ans21 =='c' or ans21 == 'B' or ans21 == 'C':
            marks -=1
        else:
            print('Invalid input')
        print('Q22: During nuclear reactions, what physical quantities are conserved?')
        print('A) Mass')
        print('B) Energy')
        print('C) Both')
        print('D) None of the above')
        ans22 = input('Answer: ')
        if ans22 == 'c' or ans22 == 'C':
            marks = marks +4
        elif ans22 == 'a' or ans22== 'b' or ans22 == 'd' or ans22=='A' or ans22=='B' or ans22 =='D':
            marks = marks -1
        else:
            print("Invalid input")
        print('Q23: What does change in magnetic flux produces in the closed loop conductor?')
        print('A) Current')
        print('B) Voltage')
        print('C) Magnetic field')
        print('D) None of the above')
        ans23 = input('Answer: ')
        if ans23 == 'b' or ans23 == 'B':
            marks = marks +4
        elif ans23 == 'a' or ans23 == 'c' or ans23 == 'd' or ans23 =='A' or ans23=='C' or ans23 =='D':
            marks = marks -1
        else:
            print("Invalid input")
        print('Q24: Which term is denoted for the friction in fluids?')
        print('A) Viscosity')
        print('B) Fluid index')
        print('C) Fluidity')
        print('D) Surface tension')
        ans24 = input('Answer: ')
        if ans24 == 'a' or ans24 == 'A':
            marks += 4
        elif ans24 == 'b' or ans24 == 'B' or ans24 == 'c' or ans24 == 'C' or ans24 == 'd' or ans24 == 'D':
            marks -=1
        else:
            print('Invalid input')
        print('Q25: What is the nature of "Vanadium Pentoxide"?')
        print('A) Acidic')
        print('B) Basic')
        print('C) Neutral')
        print('D) Amphoteric')
        ans25 = input('Answer: ')
        if ans25 == 'd' or ans25 == 'D':
            marks += 4
        elif ans25 == 'a' or ans25 == 'A' or ans25 == 'b' or ans25 =='c' or ans25 == 'B' or ans25 == 'C':
            marks -=1
        else:
            print('Invalid input')
        print('Your test score out of 100 is', marks)
    elif op1 == 'f':
        user_points = 0
        comp_points = 0
        for i in range(3):
            user_input = input('Choose: "Rock", "Paper", "Scissor": ').lower().strip()
            options = ['rock', 'paper', 'scissor']
            computer = random.choice(options)
            if user_input == computer:
                print('Computer chose: ', computer)
                print('It is a tie.')
            elif (user_input == 'rock' and computer == 'paper') or (user_input == 'paper' and computer == 'scissor') or (user_input == 'scissor' and computer == 'rock'):
                print('Computer chose:' , computer)
                comp_points += 1
                print('Your score: ', user_points)
                print('Computer score: ', comp_points)
            elif (computer == 'rock' and user_input == 'paper') or (computer == 'paper' and user_input == 'scissor') or (computer == 'scissor' and user_input == 'rock'):
                print('Computer chose: ', computer)
                user_points += 1
                print('Your score: ', user_points)
                print('Computer score: ', comp_points)
            else:
                print('You lost a chance')
                print('Invalid input, try again')
        if user_points > comp_points:
            print('You win')
        elif user_points < comp_points:
            print('Computer wins')
        else:
            print('It is a tie')
    elif op1 == 'g':
        list_len = int(input('Enter the length of the list (i.e. If 10 things are to be done in a day then write 10). '))
        for i in range(1, list_len+1):
            print(i, end=' ')
            to_do = input(">>> ")
        print("This is your to-do list, hope you will do your best :)")
    elif op1 == 'h':
        print("Enter number in the elements shown")
        A = int(input('a11: '))
        B = int(input('a12: '))
        C = int(input('a13: '))
        D = int(input('a21: '))
        E = int(input('a22: '))
        F = int(input('a23: '))
        G = int(input('a31: '))
        H = int(input('a32: '))
        I = int(input('a33: '))
        r1 = [A,B,C]
        r2 = [D,E,F]
        r3 = [G,H,I]
        print("First Matrix is:")
        print(r1)
        print(r2)
        print(r3)
        J = int(input('b11: '))
        K = int(input('b12: '))
        L = int(input('b13: '))
        M = int(input('b21: '))
        N = int(input('b22: '))
        O = int(input('b23: '))
        P = int(input('b31: '))
        Q = int(input('b32: '))
        R = int(input('b33: '))
        c1 = [J,M,P]
        c2 = [K,N,Q]
        c3 = [L,O,R]
        R1 = [J,K,L]
        R2 = [M,N,O]
        R3 = [P,Q,R]
        print("Second Matrix is:")
        print(R1)
        print(R2)
        print(R3)
        for i in range(0,1):
            p11 = r1[i]*c1[i]+r1[i+1]*c1[i+1]+r1[i+2]*c1[i+2]
            p12 = r1[i]*c2[i]+r1[i+1]*c2[i+1]+r1[i+2]*c2[i+2]
            p13 = r1[i]*c3[i]+r1[i+1]*c3[i+1]+r1[i+2]*c3[i+2]
            p21 = r2[i]*c1[i]+r2[i+1]*c1[i+1]+r2[i+2]*c1[i+2]
            p22 = r2[i]*c2[i]+r2[i+1]*c2[i+1]+r2[i+2]*c2[i+2]
            p23 = r2[i]*c3[i]+r2[i+1]*c3[i+1]+r2[i+2]*c3[i+2]
            p31 = r3[i]*c1[i]+r3[i+1]*c1[i+1]+r3[i+2]*c1[i+2]
            p32 = r3[i]*c2[i]+r3[i+1]*c2[i+1]+r3[i+2]*c2[i+2]
            p33 = r3[i]*c3[i]+r3[i+1]*c3[i+1]+r3[i+2]*c3[i+2]
        print("Product of the 2 matrices is:")    
        l1 = [p11,p12,p13]
        l2 = [p21,p22,p23]
        l3 = [p31,p32,p33]
        print(l1)
        print(l2)
        print(l3)
    elif op1 == 'exit':
        if hour>20 and hour<=23:
            print(f'Good Night {name}')
        else:
            print(f'Bye Bye {name}')
        break
    else:
        print('Invalid input')
    
        
        
        
