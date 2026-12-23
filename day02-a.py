from collections import Counter

program="yygoyovgyovyorrrorvovyvrogvrroorrvvvoorgrorrrgyrryovyyovrygrooyvoroovyroyoovyvoovvrroyvrvyggrroyvyorvoyrvgrrvvrorroryrvorvovyyrgyorryovyvvryggyovvyvovvrvovovrgvrvgovoyrrrrrvovrgvyyogogorvvgrrvoyoyrvryyvyrroyvgvrvvvvrororrrryyrvvovyooooroygvrvrorvrvrvoogrryggovogvygrvvrgvoorvgyyyrgryvvovrgvoorrvgrgyvyvvovoroororvgorrgvgyorgovvovrovorvroovrgvyovorogvovrrovorvyoooorogoygvvvvvgvyrogovgyovgrrrgyvrrgovrrorogrrorvyrvoyovorvygroyrorrgyyyrogryvyvvrovgvorvggvoovgroooyrrvyggygoryroyvorrvyovorrovyvovogyvrrvyoorgovoyggygvgrrgrvrrorvrggyvovoyvyyryoyoovyryrvyorgrrrvvrvrvvoyyvrvvgoyvvoovrvvvvgvyvyovgvrooyoogvgoogvyoorvrvrgvrvorogovvvrogvvoyggvygroooyrrrgyrrooryoovrvoyggrygyoorgyyrvrrrvvogoroyovorgryrroorrooogvrogyyryrorrgrrvogoyooroogyroorvryrggoovorrvygvvrgogooryrvvrvrgggyovrggyooovrgoggrvoyooggrvoorvygyrryvrgoryooorvgrgogovgrvyyooogrorgoyoyyyryryvvyyvrrrogvygrrrvvrgvoorgrrrygvvroroovovryrgoryrgrrvoyvgvgvorovorvvyvgrryrrryoyvyoorrorogyovyovrrrgryvrrrroorvogvvvyvggovyyvro"
position=0
distance=0
total_distance=0
next_pos=0

with open("waypoints_test.txt", "r") as file:
    waypoints = file.read().strip()

waypoint_length = (len(waypoints))

print(waypoints)
#print(waypoints.index("r"))
#print(program.index("r"))

for color in program:
    if color not in waypoints:
        print("color", color, "not found in waypoints")
        continue
    if color not in waypoints[next_pos +1:]:
        # print("currentwaypoint:", len(waypoint_length))
        waypoints += waypoints
        waypoint_length = (len(waypoints))
    print("waypoints_left:", waypoints[next_pos +1:])
    print("position:", position, "color:", color)
    print("next_pos:", next_pos, "waypoint_length:", waypoint_length)

    next_pos = waypoints.index(color, position + 1)
    total_distance += next_pos - position
    position = next_pos

print("total distance traveled:", total_distance)