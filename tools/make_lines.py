#!/usr/bin/env python3
"""Episode 10 script, the Season 1 finale (research/plan.pdf): "The name in the beam". Bethlehem Steel closed, but its name is
rolled into the steel still holding up America. Each chapter opens on a place the steel went: the word BETHLEHEM is stamped onto it,
with the year. No chapter ends on a question. Output: audio/lines.json (AI33 narrator) and script.md. Every fact is in FACTS.md.
Entry: id, chapter, text (spoken, numbers as words), subs (caption lines, digits). Quote cards (Q) are silent; 'hold' = seconds."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_0dPqNXnhg2bmxQv1WKDp'   # Storyteller Oxley, the series narrator
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs)))
def Q(ch, i, hold, **card): C.append((ch, i, '', [])); CARDS[i] = dict(hold=hold, **card)

# ── cold open · the word in the beam ──
L('hook', 'h01', "Somewhere in America tonight, there's a basement with a steel beam across the ceiling.",
  "Somewhere in America tonight, there's a basement", "with a steel beam across the ceiling.")
L('hook', 'h02', "Painted over, maybe. Hung with a light bulb, or a row of old coats.",
  "Painted over, maybe.", "Hung with a light bulb, or a row of old coats.")
L('hook', 'h03', "Run a flashlight along it, and in some houses you'll find a word rolled into the metal. Raised letters, about an inch high.",
  "Run a flashlight along it, and in some houses", "you'll find a word rolled into the metal.", "Raised letters, about an inch high.")
L('hook', 'h04', "Bethlehem.", "BETHLEHEM.")
L('hook', 'h05', "The same word is in the Golden Gate Bridge. It's in the Chrysler Building, and in the George Washington Bridge. It went into ships, and guns, and the frames of New York's tallest towers.",
  "The same word is in the Golden Gate Bridge.", "It's in the Chrysler Building,", "and in the George Washington Bridge.", "It went into ships, and guns,", "and the frames of New York's tallest towers.")
L('hook', 'h06', "The company that rolled it has been gone for more than twenty years. Its pension plan ran out of money. Its headquarters was blown up in front of a crowd.",
  "The company that rolled it", "has been gone for more than twenty years.", "Its pension plan ran out of money.", "Its headquarters was blown up in front of a crowd.")
L('hook', 'h07', "But the steel never got the news. It's still up there, holding.",
  "But the steel never got the news.", "It's still up there, holding.")
L('hook', 'h08', "This is the last town of our first season. The one whose steel is in all the others. And it starts on Christmas Eve.",
  "This is the last town of our first season.", "The one whose steel is in all the others.", "And it starts on Christmas Eve.")
L('hook', 'h09', "This is Mill Town.", "This is Mill Town.")   # AUDIO: title-sequence/audio/this_is_mill_town_tag.wav, 1.2 s into the title clip

# ── 1741 · A town named on Christmas Eve ──
L('y1741', 'a01', "Bethlehem, seventeen forty-one.", "Bethlehem, 1741")
L('y1741', 'a02', "In the winter of seventeen forty-one, a small group of Moravians, Protestant settlers from Germany, were building a log house on the Lehigh River in Pennsylvania.",
  "In the winter of 1741, a small group of Moravians,", "Protestant settlers from Germany,", "were building a log house on the Lehigh River in Pennsylvania.")
L('y1741', 'a03', "On Christmas Eve, their leader, Count Zinzendorf, held a service in the house, with the animals in the stable next door. That night, the settlement got its name. Bethlehem.",
  "On Christmas Eve, their leader, Count Zinzendorf,", "held a service in the house,", "with the animals in the stable next door.", "That night, the settlement got its name. Bethlehem.")
L('y1741', 'a04', "The Moravians built in stone, and many of their buildings are still standing on Church Street.",
  "The Moravians built in stone,", "and many of their buildings are still standing on Church Street.")
L('y1741', 'a05', "Across the river, a different town grew up. South Bethlehem. In eighteen fifty-seven, a few businessmen started an iron works there, the Saucona Iron Company. Within a few years it was the Bethlehem Iron Company.",
  "Across the river, a different town grew up. South Bethlehem.", "In 1857, a few businessmen started an iron works there,", "the Saucona Iron Company.", "Within a few years it was the Bethlehem Iron Company.")
L('y1741', 'a06', "In eighteen sixty-five, the railroad builder Asa Packer founded a university on the hill above it, Lehigh, to train the engineers it would need.",
  "In 1865, the railroad builder Asa Packer", "founded a university on the hill above it, Lehigh,", "to train the engineers it would need.")
L('y1741', 'a07', "By the eighteen-eighties, the works stretched for a mile along the river, and its smoke rose over the Moravian rooftops.",
  "By the 1880s, the works stretched for a mile along the river,", "and its smoke rose over the Moravian rooftops.")
L('y1741', 'a08', "Christmas never left. In nineteen thirty-seven, the city started calling itself the Christmas City. And a star still shines over it from South Mountain.",
  "Christmas never left. In 1937,", "the city started calling itself the Christmas City.", "And a star still shines over it from South Mountain.")

# ── 1893 · Chicago ──
L('y1893', 'b01', "Chicago, eighteen ninety-three.", "Chicago, 1893")
L('y1893', 'b02', "The first place the steel went to show off was a fair.",
  "The first place the steel went to show off was a fair.")
L('y1893', 'b03', "For the World's Fair of eighteen ninety-three, an engineer named George Ferris promised something to beat the Eiffel Tower. A wheel, two hundred and sixty-four feet high, that would carry two thousand people at a time.",
  "For the World's Fair of 1893, an engineer named George Ferris", "promised something to beat the Eiffel Tower.", "A wheel, 264 feet high,", "that would carry 2,000 people at a time.")
L('y1893', 'b04', "The whole wheel turned on one axle. Nobody in America had ever forged a single piece of steel that big.",
  "The whole wheel turned on one axle.", "Nobody in America had ever forged", "a single piece of steel that big.")
L('y1893', 'b05', "Bethlehem Iron did. Forty-five feet long, and more than forty tons.",
  "Bethlehem Iron did.", "45 feet long, and more than 40 tons.")
L('y1893', 'b06', "Bethlehem could make pieces like that because of the Navy. In the eighteen-eighties, it had built giant presses and hammers to forge armor plate and guns for America's new steel warships.",
  "Bethlehem could make pieces like that because of the Navy.", "In the 1880s, it had built giant presses and hammers", "to forge armor plate and guns", "for America's new steel warships.")
L('y1893', 'b07', "Armor and guns became Bethlehem's big business. And they made it worth buying.",
  "Armor and guns became Bethlehem's big business.", "And they made it worth buying.")

# ── 1908 · Schwab's bet ──
L('y1908', 'c01', "New York, nineteen-oh-eight.", "New York, 1908")
L('y1908', 'c02', "The buyer was Charles Schwab. He'd started as a stake driver in a Carnegie mill, and at thirty-nine he was the first president of U.S. Steel, the biggest company in the world.",
  "The buyer was Charles Schwab.", "He'd started as a stake driver in a Carnegie mill,", "and at 39 he was the first president of U.S. Steel,", "the biggest company in the world.")
L('y1908', 'c03', "He left, took over Bethlehem, and in nineteen-oh-four renamed it the Bethlehem Steel Corporation.",
  "He left, took over Bethlehem,", "and in 1904 renamed it the Bethlehem Steel Corporation.")
L('y1908', 'c04', "Then he made a bet. In those days, the big beams in a building were built up from pieces: plates and angles, riveted together by hand.",
  "Then he made a bet. In those days,", "the big beams in a building were built up from pieces:", "plates and angles, riveted together by hand.")
L('y1908', 'c05', "An inventor named Henry Grey had a mill that could roll a wide beam in one piece, flanges and all. U.S. Steel had passed on it. Schwab put Bethlehem's money behind it.",
  "An inventor named Henry Grey had a mill", "that could roll a wide beam in one piece, flanges and all.", "U.S. Steel had passed on it.", "Schwab put Bethlehem's money behind it.")
L('y1908', 'c06', "The Grey mill started rolling in nineteen-oh-eight. Stronger beams, made faster, with fewer rivets. For years, Bethlehem was the only big maker of them in America.",
  "The Grey mill started rolling in 1908.", "Stronger beams, made faster, with fewer rivets.", "For years, Bethlehem was the only big maker of them in America.")
L('y1908', 'c07', "And as each beam came off the rolls, the name of the mill went into its web. Bethlehem.",
  "And as each beam came off the rolls,", "the name of the mill went into its web. BETHLEHEM.")
L('y1908', 'c08', "Skyscrapers could now go up a floor at a time, as fast as the steel arrived. New York's skyline was about to be built.",
  "Skyscrapers could now go up a floor at a time,", "as fast as the steel arrived.", "New York's skyline was about to be built.")

# ── 1910 · Sunday ──
L('y1910', 'd01', "South Bethlehem, nineteen-ten.", "South Bethlehem, 1910")
L('y1910', 'd02', "The men who rolled those beams worked twelve hours a day. Many of them, seven days a week. Sunday was a working day.",
  "The men who rolled those beams worked twelve hours a day.", "Many of them, seven days a week.", "Sunday was a working day.")
L('y1910', 'd03', "On the fourth of February, nineteen-ten, a group of machinists walked out over Sunday work and overtime. Within days, about nine thousand men had joined them.",
  "On 4 February 1910, a group of machinists walked out", "over Sunday work and overtime.", "Within days, about 9,000 men had joined them.")
L('y1910', 'd04', "The company called in the Pennsylvania State Police. On horseback, they rode through the streets of South Bethlehem. One man was shot dead.",
  "The company called in the Pennsylvania State Police.", "On horseback, they rode through the streets of South Bethlehem.", "One man was shot dead.")
L('y1910', 'd05', "After a hundred and four days, the strike ended. The men went back without a union.",
  "After 104 days, the strike ended.", "The men went back without a union.")
L('y1910', 'd06', "But Washington had been watching. The strike pushed the federal government to investigate working hours in the whole steel industry, and what it found was printed for Congress to read.",
  "But Washington had been watching.", "The strike pushed the federal government", "to investigate working hours in the whole steel industry,", "and what it found was printed for Congress to read.")
L('y1910', 'd07', "The twelve-hour day lasted in steel until nineteen twenty-three.",
  "The twelve-hour day lasted in steel until 1923.")

# ── 1937 · Golden Gate ──
L('y1937', 'e01', "San Francisco, nineteen thirty-seven.", "San Francisco, 1937")
L('y1937', 'e02', "This bridge is the most famous piece of steel in America.",
  "This bridge is the most famous piece of steel in America.")
L('y1937', 'e03', "Its steel was made in Pennsylvania mills. Then a Bethlehem company, McClintic-Marshall, shaped it into towers and beams, and shipped it west by rail and through the Panama Canal.",
  "Its steel was made in Pennsylvania mills.", "Then a Bethlehem company, McClintic-Marshall,", "shaped it into towers and beams,", "and shipped it west by rail and through the Panama Canal.")
L('y1937', 'e04', "The two towers went up seven hundred and forty-six feet above the water. The Golden Gate Bridge opened in May nineteen thirty-seven.",
  "The two towers went up 746 feet above the water.", "The Golden Gate Bridge opened in May 1937.")
L('y1937', 'e05', "And that was one job. Look at what else the steel went into.",
  "And that was one job.", "Look at what else the steel went into.")
L('y1937', 'e06', "The Chrysler Building, nineteen-thirty. The George Washington Bridge, and the Waldorf Astoria, nineteen thirty-one. Rockefeller Center, through the thirties.",
  "The Chrysler Building, 1930.", "The George Washington Bridge, and the Waldorf Astoria, 1931.", "Rockefeller Center, through the thirties.")
L('y1937', 'e07', "Later, the Verrazzano-Narrows Bridge, the longest suspension span in the world when it opened in nineteen sixty-four. And Madison Square Garden.",
  "Later, the Verrazzano-Narrows Bridge,", "the longest suspension span in the world", "when it opened in 1964. And Madison Square Garden.")
L('y1937', 'e08', "Between nineteen-oh-five and the end of the century, Bethlehem made more than a billion tons of steel.",
  "Between 1905 and the end of the century,", "Bethlehem made more than a billion tons of steel.")

# ── 1941 · The union at last ──
L('y1941', 'f01', "Bethlehem, nineteen forty-one.", "Bethlehem, 1941")
L('y1941', 'f02', "In November nineteen thirty-five, Walker Evans, a government photographer, stood in a Bethlehem graveyard and pointed his camera at the steelworkers' houses and the mill behind them.",
  "In November 1935, Walker Evans, a government photographer,", "stood in a Bethlehem graveyard and pointed his camera", "at the steelworkers' houses and the mill behind them.")
L('y1941', 'f03', "The people in those houses still had no union. Bethlehem ran its own company union instead, and kept the real ones out.",
  "The people in those houses still had no union.", "Bethlehem ran its own company union instead,", "and kept the real ones out.")
L('y1941', 'f04', "In nineteen thirty-six, a new union set out to organize all of steel: the Steel Workers Organizing Committee, led by Philip Murray.",
  "In 1936, a new union set out to organize all of steel:", "the Steel Workers Organizing Committee,", "led by Philip Murray.")
L('y1941', 'f05', "U.S. Steel signed with it in nineteen thirty-seven, without a strike. Bethlehem and the other companies they called Little Steel refused, and fought it for four more years.",
  "U.S. Steel signed with it in 1937, without a strike.", "Bethlehem and the other companies they called Little Steel", "refused, and fought it for four more years.")
L('y1941', 'f06', "In nineteen forty-one, with war orders piling up, the Bethlehem plant struck again. This time the government held a vote, and the workers voted the union in.",
  "In 1941, with war orders piling up,", "the Bethlehem plant struck again.", "This time the government held a vote,", "and the workers voted the union in.")
L('y1941', 'f07', "Thirty-one years after the Sunday strike, the men under the furnaces had a union of their own.",
  "Thirty-one years after the Sunday strike,", "the men under the furnaces had a union of their own.")

# ── 1943 · The arsenal ──
L('y1943', 'g01', "Baltimore, nineteen forty-three.", "Baltimore, 1943")
L('y1943', 'g02', "Then came the war. And Bethlehem Steel became one of the biggest shipbuilders in America.",
  "Then came the war. And Bethlehem Steel became", "one of the biggest shipbuilders in America.")
L('y1943', 'g03', "In September nineteen forty-one, its Fairfield yard in Baltimore launched the Patrick Henry, the first of the Liberty ships.",
  "In September 1941, its Fairfield yard in Baltimore", "launched the Patrick Henry,", "the first of the Liberty ships.")
L('y1943', 'g04', "Fifteen shipyards. By the end of the war, they had built eleven hundred and twenty-one ships. Three hundred and eighty in nineteen forty-three alone.",
  "Fifteen shipyards. By the end of the war,", "they had built 1,121 ships.", "380 in 1943 alone.")
L('y1943', 'g05', "That year, two hundred and eighty-three thousand, seven hundred and sixty-five people worked for the company. More than thirty-one thousand at the Bethlehem plant itself.",
  "That year, 283,765 people worked for the company.", "More than 31,000 at the Bethlehem plant itself.")
L('y1943', 'g06', "With the men away, women took jobs across the steel industry, in the mills and in the yards. When the war ended, many of them were let go.",
  "With the men away, women took jobs across the steel industry,", "in the mills and in the yards.", "When the war ended, many of them were let go.")
L('y1943', 'g07', "The work was dangerous, and some of the danger came later. Asbestos in the shipyards, dust and fumes in the mills. Men got sick years after they'd retired.",
  "The work was dangerous, and some of the danger came later.", "Asbestos in the shipyards, dust and fumes in the mills.", "Men got sick years after they'd retired.")
L('y1943', 'g08', "But in nineteen forty-five, Bethlehem Steel came out of the war bigger than it had ever been.",
  "But in 1945, Bethlehem Steel came out of the war", "bigger than it had ever been.")

# ── 1972 · The tower with extra corners ──
L('y1972', 'k01', "Bethlehem, nineteen seventy-two.", "Bethlehem, 1972")
L('y1972', 'k02', "In nineteen seventy-two, the company moved into a new headquarters. Martin Tower. Twenty-one floors, the tallest building in the Lehigh Valley.",
  "In 1972, the company moved into a new headquarters.", "Martin Tower. 21 floors,", "the tallest building in the Lehigh Valley.")
L('y1972', 'k03', "It was built in the shape of a cross. A square tower has four corners on each floor. A cross has eight. More corner offices, for more executives.",
  "It was built in the shape of a cross.", "A square tower has four corners on each floor.", "A cross has eight.", "More corner offices, for more executives.")
L('y1972', 'k04', "The executives inside it had been through thirty years of good times. But the world outside was changing.",
  "The executives inside it", "had been through thirty years of good times.", "But the world outside was changing.")
L('y1972', 'k05', "Japan and Europe had rebuilt their mills after the war, with newer furnaces. Imported steel got cheaper. At home, small mini-mills melted scrap in electric furnaces, with far fewer workers.",
  "Japan and Europe had rebuilt their mills after the war,", "with newer furnaces. Imported steel got cheaper.", "At home, small mini-mills melted scrap in electric furnaces,", "with far fewer workers.")
L('y1972', 'k06', "Bethlehem had big old plants, high wages, and promises to tens of thousands of retirees. Its managers kept the old furnaces running, and put off the hard choices.",
  "Bethlehem had big old plants, high wages,", "and promises to tens of thousands of retirees.", "Its managers kept the old furnaces running,", "and put off the hard choices.")
L('y1972', 'k07', "In nineteen eighty, the company still had ninety thousand jobs. Then it began to shrink, fast.",
  "In 1980, the company still had 90,000 jobs.", "Then it began to shrink, fast.")
L('y1972', 'k08', "In nineteen eighty-two, Billy Joel had a hit about the Lehigh Valley's mills, called Allentown. Everyone here knew which mills he meant.",
  "In 1982, Billy Joel had a hit about the Lehigh Valley's mills,", "called \"Allentown.\"", "Everyone here knew which mills he meant.")

# ── 1995 · The last cast ──
L('y1995', 'm01', "Bethlehem, nineteen ninety-five.", "Bethlehem, 1995")
L('y1995', 'm02', "On the eighteenth of November, nineteen ninety-five, the last iron was cast at Bethlehem.",
  "On 18 November 1995,", "the last iron was cast at Bethlehem.")
L('y1995', 'm03', "The last furnace was tapped one more time. Workers stood around it and watched. Then the furnace was banked, and the steel town's fires went out after a hundred and thirty-eight years.",
  "The last furnace was tapped one more time.", "Workers stood around it and watched.", "Then the furnace was banked,", "and the steel town's fires went out after 138 years.")
L('y1995', 'm04', "Steelmaking in Bethlehem was over.",
  "Steelmaking in Bethlehem was over.")
L('y1995', 'm05', "The company kept going elsewhere. At Burns Harbor, on Lake Michigan in Indiana, a plant it built in the sixties still makes steel today, for another owner, Cleveland-Cliffs.",
  "The company kept going elsewhere.", "At Burns Harbor, on Lake Michigan in Indiana,", "a plant it built in the sixties still makes steel today,", "for another owner, Cleveland-Cliffs.")
L('y1995', 'm06', "But in Bethlehem, the five blast furnaces stood cold, in a line along the river.",
  "But in Bethlehem, the five blast furnaces stood cold,", "in a line along the river.")

# ── 2001 · The pension ──
L('y2001', 'n01', "Bethlehem, two thousand and one.", "Bethlehem, 2001")
L('y2001', 'n02', "On the fifteenth of October, two thousand and one, Bethlehem Steel filed for bankruptcy.",
  "On 15 October 2001,", "Bethlehem Steel filed for bankruptcy.")
L('y2001', 'n03', "By then it had about thirteen thousand workers, and far more retirees. For every person on the payroll, there were several drawing a pension.",
  "By then it had about 13,000 workers, and far more retirees.", "For every person on the payroll,", "there were several drawing a pension.")
L('y2001', 'n04', "In December two thousand and two, the government agency that insures pensions took over the plan. It was three point nine billion dollars short. Ninety-five thousand people were in it.",
  "In December 2002, the government agency that insures pensions", "took over the plan. It was $3.9 billion short.", "95,000 people were in it.")
L('y2001', 'n05', "The agency paid the pensions it guaranteed. But many people got less than they'd been promised, especially those who'd retired early.",
  "The agency paid the pensions it guaranteed.", "But many people got less than they'd been promised,", "especially those who'd retired early.")
L('y2001', 'n06', "And in two thousand and three, the company's health care for retirees ended.",
  "And in 2003, the company's health care for retirees ended.")
L('y2001', 'n07', "That spring, what was left of Bethlehem Steel was sold, for about one and a half billion dollars, to a company that had been founded the year before.",
  "That spring, what was left of Bethlehem Steel was sold,", "for about $1.5 billion,", "to a company that had been founded the year before.")
L('y2001', 'n08', "The name came off the company. It stayed on the beams.",
  "The name came off the company. It stayed on the beams.")

# ── 2009 · Furnaces over a casino ──
L('y2009', 'p01', "Bethlehem, two thousand and nine.", "Bethlehem, 2009")
L('y2009', 'p02', "Here's what's still standing.", "Here's what's still standing.")
L('y2009', 'p03', "In May two thousand and nine, a casino opened on the old plant, Sands Bethlehem. It cost seven hundred and forty-three million dollars. Today it's called Wind Creek.",
  "In May 2009, a casino opened on the old plant, Sands Bethlehem.", "It cost $743 million.", "Today it's called Wind Creek.")
L('y2009', 'p04', "The builders kept the five blast furnaces, the ore trestle, and the old machine shop. Next to them, an arts campus, SteelStacks, holds concerts in the shadow of the stacks.",
  "The builders kept the five blast furnaces, the ore trestle,", "and the old machine shop. Next to them, an arts campus,", "SteelStacks, holds concerts in the shadow of the stacks.")
L('y2009', 'p05', "At night, the furnaces are lit up in colour.",
  "At night, the furnaces are lit up in colour.")
L('y2009', 'p06', "Martin Tower stood empty from two thousand and seven. On the nineteenth of May, twenty nineteen, a crowd gathered before dawn to watch it come down. It fell in seconds.",
  "Martin Tower stood empty from 2007.", "On 19 May 2019, a crowd gathered before dawn", "to watch it come down.", "It fell in seconds.")
L('y2009', 'p07', "And the city found other work. Warehouses, hospitals, Lehigh University. The twenty twenty census counted seventy-five thousand, seven hundred and eighty-one people in Bethlehem. More than when the plant was at its peak.",
  "And the city found other work.", "Warehouses, hospitals, Lehigh University.", "The 2020 census counted 75,781 people in Bethlehem.", "More than when the plant was at its peak.")

# ── ten towns · the roll call ──
L('roll', 'r01', "Ten towns. Ten Sundays.", "Ten towns. Ten Sundays.")
L('roll', 'r02', "Kannapolis, where the towels came from.", "Kannapolis, where the towels came from.")
L('roll', 'r03', "Newton, Iowa, and the washing machines.", "Newton, Iowa, and the washing machines.")
L('roll', 'r04', "Flint, where workers sat down and wouldn't get up.", "Flint, where workers sat down and wouldn't get up.")
L('roll', 'r05', "The Sears catalog, which came to every farmhouse.", "The Sears catalog, which came to every farmhouse.")
L('roll', 'r06', "Rochester, and the yellow box of film.", "Rochester, and the yellow box of film.")
L('roll', 'r07', "Youngstown, and its Black Monday.", "Youngstown, and its Black Monday.")
L('roll', 'r08', "Kenosha, and its cars.", "Kenosha, and its cars.")
L('roll', 'r09', "The TVs of Zenith and RCA.", "The TVs of Zenith and RCA.")
L('roll', 'r10', "Schenectady, and the sign GE built.", "Schenectady, and the sign GE built.")
L('roll', 'r11', "And Bethlehem, whose steel is in the bridges between them.", "And Bethlehem,", "whose steel is in the bridges between them.")
L('roll', 'r12', "To everyone who has watched Season One: thank you.", "To everyone who has watched Season 1: thank you.")
L('roll', 'r13', "If your family worked in any of these towns, tell us their story in the comments. We're gathering them for a special episode.",
  "If your family worked in any of these towns,", "tell us their story in the comments.", "We're gathering them for a special episode.")
L('roll', 'r14', "And check the beam in your basement. It might have been made in Bethlehem.", "And check the beam in your basement.", "It might have been made in Bethlehem.")

# ── Season 2 teaser ──
L('next', 's01', "Next season, we go further back, and closer to the trouble. A railroad strike that spread across a country.",
  "Next season, we go further back, and closer to the trouble.", "A railroad strike that spread across a country.")
L('next', 's02', "A town that fought a private army on its own riverbank.", "A town that fought a private army on its own riverbank.")
L('next', 's03', "And a holiday march that ended at a steel plant gate.", "And a holiday march that ended at a steel plant gate.")
L('next', 's04', "Season Two starts next Sunday.", "Season 2 starts next Sunday.")

os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=V, text=sp, subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · The word in the beam', 'y1741': '1741 · A town named on Christmas Eve', 'y1893': '1893 · Chicago', 'y1908': "1908 · Schwab's bet",
         'y1910': '1910 · Sunday', 'y1937': '1937 · Golden Gate', 'y1941': '1941 · The union at last', 'y1943': '1943 · The arsenal',
         'y1972': '1972 · The tower with extra corners', 'y1995': '1995 · The last cast', 'y2001': '2001 · The pension', 'y2009': '2009 · Furnaces over a casino',
         'roll': 'Ten towns', 'next': 'Season 2'}
out, last = ['# What Happened to Bethlehem Steel? It\'s Still Holding Up America — script', '',
             'Season 1 finale. Each chapter opens on a place the steel went, with BETHLEHEM stamped on it and the year. No chapter ends on a question.', ''], None
for ch, i, sp, su in C:
    if ch != last: out += ['', f'## {names[ch]}', '']; last = ch
    if su: out.append(f'**{i}** ' + ' '.join(su))
    else:
        c = CARDS[i]; out.append(f'**{i}** *[on screen, silent]* {" ".join(c["q"])} — {c["who"]}, {c["role"]} ({c["src"]})')
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 140:.1f} min of speech')
long = [(i, s) for _, i, _, su in C for s in su if len(s) > 64]; print('long caption lines:', long)
