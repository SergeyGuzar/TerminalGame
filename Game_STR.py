import colorama
RED = colorama.Fore.RED
LIGHTWHITE_EX = colorama.Fore.LIGHTWHITE_EX
CYAN = colorama.Fore.CYAN
WHITE_1 = colorama.Back.WHITE
BRIGHT = colorama.Style.BRIGHT
GREEN = colorama.Fore.GREEN 
YELLOW = colorama.Fore.YELLOW
print(f"{BRIGHT}ЦЕ ТВОЇ ЖИТТЯ → {RED}♥ ♥ ♥", colorama.Style.RESET_ALL)
print(f"{BRIGHT}Якщо ти зробиш не вірний хід то одне життя пропаде \nЯкщо вони вичерпаються гра закінчиться")
print (f"{BRIGHT}Є одне правило гри, відповідати тільки цифрою твого варіанта відповіді")
while True:
    question_1 = input(f"{LIGHTWHITE_EX}Ти готов починати???(так або ні): ")
    if question_1 == "так" or question_1 == "Так":
        print(f"{RED}\t♥ ♥ ♥", colorama.Style.RESET_ALL)
        print(f"{YELLOW}    Одного вечора ти як завжди прогулюєшся по вулиці \nІ раптом бачиш як грабіжники обкрадають будинок.", colorama.Style.RESET_ALL)
        print(f"{LIGHTWHITE_EX}1.Пройти повз будинок")
        print("2.Зателефонувати до поліції")
        print("3.Піти та розібратися самому", colorama.Style.RESET_ALL)
        while True:
            question_2 = input(f"{CYAN}Твій варіант відповіді: ")
            if question_2 == "1":
                print(f"{YELLOW}\n    Ти проходиш повз будинок, але тебе побачив один з напарників який чекав в машині.\nВін вийшов з машини та хоче тебе схопити", colorama.Style.RESET_ALL)
                print(f"{LIGHTWHITE_EX}1.Спробувати втекти")
                print("2.Спробувати відбитися", colorama.Style.RESET_ALL)
                while True:
                    quest_1 = input(f"{CYAN}Твої дії?: ")
                    if quest_1 == "1":
                        print(f"{RED}\n\t♥ ♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                        print(f"{YELLOW}    Грабіжник був занадто швидкий і наздогнав тебе\nВін тебе зв'язав та посадив в машину", colorama.Style.RESET_ALL)
                        print(f"{LIGHTWHITE_EX}1.Почати кричати")
                        print("2.Просити щоб вони тебе відпустили", colorama.Style.RESET_ALL)
                        while True:
                            quest_2 = input(f"{CYAN}Твій варіант?: ")
                            if quest_2 == "1":
                                print(f"{RED}\n\t♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                                print(f"{YELLOW}    Злодію це не дуже сподобалось тому ти його розлютив.\nЧерез деякий час ви від'їжджаєте від місця злочину і ти бачиш як за вами женеться поліція", colorama.Style.RESET_ALL)
                                print(f"{GREEN}Тобі пощастило і вас наздогнали, а крадіїв затримали👍", colorama.Style.RESET_ALL)
                                print(f"{BRIGHT}Ти пройшов цю гру на одну зірку ★\nміг би і краще)", colorama.Style.RESET_ALL)
                                exit()
                            elif quest_2 == "2":
                                print(f"{GREEN}\nГарне рішення, краще не злити його", colorama.Style.RESET_ALL)
                                print(f"{YELLOW}    Декілька хвилин і ви почали покидати місце злочину\nРаптом ти бачиш що вас переслідує поліція", colorama.Style.RESET_ALL)
                                print(f"{GREEN}Як добре що вони вас наздогнали та звільнили із заручників👍", colorama.Style.RESET_ALL)
                                print(f"{BRIGHT}Ти пройшов цю гру на дві зірки ★★\nМайже на три)", colorama.Style.RESET_ALL)
                                exit()
                    elif quest_1 == "2":
                        print(f"{RED}\n\t♥ ♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                        print(f"{YELLOW}    Він виявився більш сильніше ніж ти і вдарив тебе по голові. Ти знепритомнів")
                        print("Через деякий час ти прокинувся та бачиш як вони вже втікаючи сідають в машину", colorama.Style.RESET_ALL)
                        print(f"{LIGHTWHITE_EX}1.Побігти за машиною")
                        print("2.Піти додому", colorama.Style.RESET_ALL)
                        while True:
                            quest_2 = input(f"{CYAN}Твій варіант?: ")
                            if quest_2 == "1":
                                print(f"{RED}\n\t♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                                print(f"{YELLOW}    Бігти за машиною не дуже розумна дія")
                                print("Тобі більш нічого не залишається як піти додому")
                                print("В дома ти бачиш по новинам те що грабіжники скрилися та їх не знайшли", colorama.Style.RESET_ALL)
                                print(f"{RED}\t УПС, ти програв(\nТак як грабіжники на волі, спробуй ще раз", colorama.Style.RESET_ALL)
                                exit()
                            elif quest_2 == "2":
                                print(f"{RED}\n\t♥ УПС, грабіжники скрилися", colorama.Style.RESET_ALL)
                                print(f"{YELLOW}    Приходячи додому ти дізнаєшся що крадіїв не спіймали", colorama.Style.RESET_ALL)
                                print(f"{BRIGHT}Ти пройшов цю гру на одну зірку ★\nДуже погано, спробуй краще", colorama.Style.RESET_ALL)
                                exit()
            elif question_2 == "2":
                print(f"{YELLOW}\n    Ти розповів про все поліції і вони вже виїжджають", colorama.Style.RESET_ALL)
                print(f"{LIGHTWHITE_EX}1.Дочекатись поліції біля будинку")
                print("2.Десь сховатись до приїзду поліції", colorama.Style.RESET_ALL)
                while True:
                    quest_1 = input(f"{CYAN}Твої дії?: ")
                    if quest_1 == "1":
                        print(f"{RED}\n\t♥ ♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                        print(f"{YELLOW}    Грабіжники помітили тебе та хочуть вийти на подвір'я подивитись хто ходить", colorama.Style.RESET_ALL)
                        print(f"{LIGHTWHITE_EX}1.Швидко сховатися в кущах")
                        print("2.Залишитись на подвір'ї", colorama.Style.RESET_ALL)
                        while True:
                            quest_2 = input(f"{CYAN}Твій варіант?: ")
                            if quest_2 == "1":
                                print(f"{GREEN}\n    Ти вірно зробив що сховався, тебе крадії не помітили", colorama.Style.RESET_ALL)
                                print(f"{LIGHTWHITE_EX}1.Продовжити чекати поліції в схованці")
                                print("2.Спробувати відійти подалі від будинку", colorama.Style.RESET_ALL)
                                while True:
                                    quest_3 = input(f"{CYAN}Твої дії?: ")
                                    if quest_3 == "1":
                                        print(f"{GREEN}\n    Грабіжники тебе не помітили та встигла приїхати поліція на затримання \nІ-за того що ти трішки відволік порушників")
                                        print(f"{BRIGHT}Ти пройшов гру на дві зірки ★★, непогано але можно ще краще)", colorama.Style.RESET_ALL)
                                        exit()
                                    elif quest_3 == "2":
                                        print(f"{RED}\n\t♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                                        print(f"{YELLOW}    Коли ти вийшов з хованки тебе помітили грабіжники", colorama.Style.RESET_ALL)
                                        print(f"{LIGHTWHITE_EX}1.Спробувати втекти")
                                        print("2.Спробувати відбитися від них", colorama.Style.RESET_ALL)
                                        while True:
                                            quest_4 = input(f"{CYAN}Твій варіант?: ")
                                            if quest_4 == "1":
                                                print(f"{GREEN}\n    Тобі пощастило, поки вони тебе наздоганяли приїхала поліція та затримала їх", colorama.Style.RESET_ALL)
                                                print(f"{BRIGHT}Ти пройшов гру на одну зірку ★, спробуй ще раз", colorama.Style.RESET_ALL)
                                                exit()
                                            elif quest_4 == "2":
                                                print(f"{RED}\n\t УПС, ти програв(\nГрабіжників більше ніж ти один\nТому вони тебе схопили та скрилися з місця злочину", colorama.Style.RESET_ALL)
                                                exit()
                            elif quest_2 == "2":
                                print(f"{RED}\n\t♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                                print(f"{YELLOW}    Це була не надто гарна думка,\nТебе помітили крадії та теперь хочуть тебе зв'язати\nБо свідки їм не потрібні", colorama.Style.RESET_ALL)
                                print(f"{LIGHTWHITE_EX}1.Спробувати втекти")
                                print("2.Спробувати відбитися від них", colorama.Style.RESET_ALL)
                                while True:
                                    quest_3 = input(f"{CYAN}Твій варіант?: ")
                                    if quest_3 == "1":
                                        print(f"{GREEN}\n    Тобі пощастило, поки вони тебе наздоганяли приїхала поліція та затримала їх", colorama.Style.RESET_ALL)
                                        print(f"{BRIGHT}Ти пройшов гру на одну зірку ★, спробуй ще раз", colorama.Style.RESET_ALL)
                                        exit()
                                    elif quest_3 == "2":
                                        print(f"{RED}\t УПС, ти програв(\nГрабіжників більше ніж ти один\nтому вони тебе схопили та скрилися з місця злочину", colorama.Style.RESET_ALL)
                                        exit()
                    elif quest_1 == "2":
                        print(f"{GREEN}\n    Гарна думка!", colorama.Style.RESET_ALL)
                        print(f"{YELLOW}Ти відійшов від дому та чекаєш коли приїде поліція.\nПриїхала поліція на місце злочину та почали затримувати грабіжників.\nТи бачиш як один з них тікає", colorama.Style.RESET_ALL)
                        print(f"{LIGHTWHITE_EX}1.Погнатися за ним")
                        print("2.Сказати поліції що грабіжник втікає", colorama.Style.RESET_ALL)
                        while True:
                            quest_2 = input(f"{CYAN}Твій варіант?: ")
                            if quest_2 == "1":
                                print(f"{RED}\n\t♥ ♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                                print(f"{YELLOW}    Ти погнався за ним, але він швидше за тебе та просто втік")
                                print("Ти розповів все поліції і вони сказали що знайдуть його")
                                print("Повернувшись додому ти бачиш як двері в твій будинок вскриті", colorama.Style.RESET_ALL)
                                print(f"{LIGHTWHITE_EX}1.Зайти в будинок")
                                print("2.Подзвонити поліції", colorama.Style.RESET_ALL)
                                while True:
                                    quest_3 = input(f"{CYAN}Твій варіант?: ")
                                    if quest_3 == "1":
                                        print(f"{RED}\n\t♥ УПС, не те обрав", colorama.Style.RESET_ALL) 
                                        print(f"{YELLOW}    Заходячи в будинок тебе хтось зі спини б'є по голові і ти непритомнієш")
                                        print("Прокинувшись ти бачиш як тебе зв'язали \nІ перед тобою сидить той же грабіжник який втік")
                                        print("Він вимагає викуп за тебе у поліції та раптом відходить до іншої кімнати", colorama.Style.RESET_ALL)
                                        print(f"{LIGHTWHITE_EX}1.Намагатись перерізати мотузку перетираючи її об стілець")
                                        print("2.Просто сидіди в надії на порятнуок", colorama.Style.RESET_ALL)
                                        while True:
                                            quest_4 = input(f"{CYAN}Твій варіант?: ")
                                            if quest_4 == "1":
                                                print(f"{GREEN}\n    Гарна думка!", colorama.Style.RESET_ALL)
                                                print(f"{YELLOW}Тобі вдалося перерізати мотузку\nРаптом чуєш як хтось підходить до дверей в кімнату")
                                                print("Ти вирішив сховатись за дверима і через декілька секунд заходить грабіжник", colorama.Style.RESET_ALL)
                                                print(f"{LIGHTWHITE_EX}1.Вдарити його зі спини по голові")
                                                print("2.Швидко спробувати втекти поки він не бачить", colorama.Style.RESET_ALL)
                                                while True:
                                                    quest_5 = input(f"{CYAN}Твій варіант?: ")
                                                    if quest_5 == "1":
                                                        print(f"{GREEN}\n    Від удару він знепритомнів\nТи подзвонив поліції, вони приїхали та заарештували крадія")
                                                        print(f"{BRIGHT}Ти пройшов гру на одну зірку ★, спробуй ще раз", colorama.Style.RESET_ALL)
                                                        exit()
                                                    elif quest_5 == "2":
                                                        print(f"{RED}\n\t УПС, ти програв(\nГрабіжник помітив як ти втікаєш та схопив тебе знову", colorama.Style.RESET_ALL)
                                                        exit()
                                            elif quest_4 == "2":
                                                    print(f"{RED}\n\t УПС, ти програв(\nТак як поліція не змогла знайти тебе", colorama.Style.RESET_ALL)
                                                    exit()
                                    elif quest_3 == "2":
                                        print(f"{GREEN}\n    Поліція приїхала на твій виклик та виявилось \nЩо в будинку був грабіжник який втік, вони його заарештували", colorama.Style.RESET_ALL)
                                        print(f"{BRIGHT}Ти пройшов гру на дві зірки ★★", colorama.Style.RESET_ALL)
                                        exit()
                            elif quest_2 == "2":
                                print(f"{GREEN}\n    Гарна думка!", colorama.Style.RESET_ALL)
                                print(f"{GREEN}Вони почали за ним погоню та схопили його", colorama.Style.RESET_ALL)
                                print(f"{BRIGHT}{GREEN}Ти пройшов цю гру на три зірки ★★★, це максимальна кількість🎉🎉🎉")
                                exit()
            elif question_2 == "3":
                print(f"{RED}\n\t♥ ♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                print(f"{YELLOW}    Ти вже біля дверей будинку та вони тебе помітили і почали гнатися за тобою", colorama.Style.RESET_ALL)
                print(f"{LIGHTWHITE_EX}1.Спробувати десь сховатися")
                print("2.Залишитись на місці", colorama.Style.RESET_ALL)
                while True:
                    quest_1 = input(f"{CYAN}Твій варіант?: ")
                    if quest_1 == "1":
                        print(f"{YELLOW}\n    В тебе є вибір де сховатися", colorama.Style.RESET_ALL)
                        print(f"{LIGHTWHITE_EX}1.Побігти на задній двір дому")
                        print("2.Сховатися за кущами", colorama.Style.RESET_ALL)
                        while True:
                            quest_2 = input(f"{CYAN}Твій варіант?: ")
                            if quest_2 == "1":
                                print(f"{GREEN}\n    Гарна думка!")
                                print("Ти скрився з їх поля зору, але що далі робити?", colorama.Style.RESET_ALL)
                                print(f"{LIGHTWHITE_EX}1.Дати спокійно поїхати грабіжникам")
                                print("2.Викликати поліцію та якось спробувати затримати грабіжників до приїзду", colorama.Style.RESET_ALL)
                                while True:
                                    quest_3 = input(f"{CYAN}Твій варіант?: ")
                                    if quest_3 == "1":
                                        print(f"{RED}\n\t♥ УПС, не те обрав")
                                        print("Ти програв, грабіжники спокійно скрилися з міста злочину", colorama.Style.RESET_ALL)
                                        exit()
                                    elif quest_3 == "2":
                                        print(f"{GREEN}\n    Гарна думка!", colorama.Style.RESET_ALL)
                                        print(f"{LIGHTWHITE_EX}1.Кинути каміння в скло")
                                        print("2.Почати голосно кричати", colorama.Style.RESET_ALL)
                                        while True:
                                            quest_4 = input(f"{CYAN}Твій варіант?: ")
                                            if quest_4 == "1":
                                                print(f"{GREEN}\n    Гарне рішення!")
                                                print("Поки вони шукали хто кинув каміння, вже приїхала поліція та затримала їх", colorama.Style.RESET_ALL)
                                                print(f"{BRIGHT}Ти пройшов гру на дві зірки ★★\nНепогано, але не максимум", colorama.Style.RESET_ALL)
                                                exit()
                                            elif quest_4 == "2":
                                                print(f"{RED}\n\t♥ УПС, не те обрав")
                                                print(f"{YELLOW}    Вони тебе знайшли та зв'язали", colorama.Style.RESET_ALL)
                                                print(f"{GREEN}Але тобі пощастило, встигла приїхати поліція до відїзду грабіжників та заарештувала їх", colorama.Style.RESET_ALL)
                                                print(f"{BRIGHT}Ти пройшов гру на одну зірку ★(\nСпробуй краще", colorama.Style.RESET_ALL)
                                                exit()
                            elif quest_2 == "2":
                                print(f"{RED}\n\t♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                                print(f"{YELLOW}    Ти сховався, але вони бачили що ти побіг до кущів\nВ тебе не так багато часу треба щось робити!!!", colorama.Style.RESET_ALL)
                                print(f"{LIGHTWHITE_EX}1.Спробувати втекти з місця злочину")
                                print("2.Залишитись в схованці в надії те що тебе не помітили", colorama.Style.RESET_ALL)
                                while True:
                                    quest_3 = input(f"{CYAN}Твій варіант?: ")
                                    if quest_3 == "1":
                                        print(f"{RED}\n\t УПС, ти програв(\nТобі не вдалося втекти, грабіжники тебе спіймали", colorama.Style.RESET_ALL)
                                        exit()
                                    elif quest_3 == "2":
                                        print(f"{RED}\n\t УПС, ти програв(\nВони все ж таки бачили тебе та схопили", colorama.Style.RESET_ALL)
                                        exit()
                    elif quest_1 == "2":
                            print(f"{RED}\n\t♥ УПС, не те обрав", colorama.Style.RESET_ALL)
                            print(f"{YELLOW}    Грабіжники схопили тебе та зв'язали\nВони одягли на тебе мішок щоб ти не бачив куди ви їдете")
                            print("Приїхавши в якись будинок, крадії почали вивантажувати все що накрали\nАле тебе залишили без нагляду", colorama.Style.RESET_ALL)
                            print(f"{LIGHTWHITE_EX}1.Спробувати якось вивільниться")
                            print("2.Просто сидіти надіючись на домогу", colorama.Style.RESET_ALL)
                            while True:
                                quest_2 = input(f"{CYAN}Твій варіант?: ")
                                if quest_2 == "1":
                                    print(f"{GREEN}\n    Гарна думка!")
                                    print("Тобі вдалося порвати мотузку", colorama.Style.RESET_ALL)
                                    print(f"{LIGHTWHITE_EX}1.Швидко подзвонити поліції, зробити вигляд що ти зав'язаний")
                                    print("2.Почати втікати", colorama.Style.RESET_ALL)
                                    while True:
                                        quest_3 = input(f"{CYAN}Твій варіант?: ")
                                        if quest_3 == "1":
                                            print(f"{GREEN}\n    Гарне рішення!")
                                            print("Приїхала поліція та заарештувала грабіжників", colorama.Style.RESET_ALL)
                                            print(f"{BRIGHT}Ти пройшов гру на одну зірку ★(\nСпробууй краще", colorama.Style.RESET_ALL)
                                            exit()
                                        elif quest_3 == "2":
                                            print(f"{RED}\n\t УПС, ти програв(\nТак як тебе схопили крадії знову", colorama.Style.RESET_ALL)
                                            exit()
                                elif quest_2 == "2":
                                    print(f"{RED}\n\t УПС, ти програв(\nТак як поліція не змогла знайти тебе", colorama.Style.RESET_ALL)
                                    exit()



    

