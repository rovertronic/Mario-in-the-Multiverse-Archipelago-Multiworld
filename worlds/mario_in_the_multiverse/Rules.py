from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

from .Global import LevelList
from .Global import AbilityList
from .Global import StarReqList

if TYPE_CHECKING:
    from .World import MitmWorld

def set_all_rules(world: MitmWorld) -> None:
    need_rope_cut = Has("Cutter") | Has("Chronos")

    # Shop Items (To prevent forcing players from buying at the start of the game)
    world.set_rule(world.get_location("Shop Item 1"), Has("Power Star", count = 10))
    world.set_rule(world.get_location("Shop Item 2"), Has("Power Star", count = 20))
    world.set_rule(world.get_location("Shop Item 3"), Has("Power Star", count = 30))
    world.set_rule(world.get_location("Shop Item 4"), Has("Power Star", count = 40))
    world.set_rule(world.get_location("Shop Item 5"), Has("Power Star", count = 50))

    # Painting Rules
    # No Rule for Super Star Ultra Painting
    world.set_rule(world.get_location("Mario in Bikini Bottom Painting"), Has("HM Fly"))
    world.set_rule(world.get_location("Piranha Pit Painting"), Has("HM Fly"))
    world.set_rule(world.get_location("Mario Mushroom Havoc Painting"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Opportunity Painting"), Has("HM Fly") & Has("Dash Booster"))
    world.set_rule(world.get_location("Bioshock Rapture Painting"), Has("Helmet & Drill"))
    world.set_rule(world.get_location("Beyond the Cursed Pizza Painting"), Has("Pizza Knight") & Has("Chronos"))
    world.set_rule(world.get_location("Mario New Mecca Painting"), Has("Chronos"))
    world.set_rule(world.get_location("DOOM Painting"), Has("Doom Shotgun"))
    world.set_rule(world.get_location("Ecruteak City Painting"), Has("HM Fly"))
    world.set_rule(world.get_location("From Russia With Love Painting"), Has("HM Fly"))
    world.set_rule(world.get_location("N-Sanity Island Painting"), Has("HM Fly"))
    world.set_rule(world.get_location("The Walking Dead: Saints, Sinners, & Mario Painting"), Has("HM Fly"))
    # No rule for Mario in Hamsterball Painting
    world.set_rule(world.get_location("Environmental Station M Painting"), Has("Dash Booster") & Has("Helmet & Drill") & Has("Pizza Knight"))

    # Ability Rules
    world.set_rule(world.get_location("Bubble Hat"), need_rope_cut)
    world.set_rule(world.get_location("Shock Rocket"), Has("Cutter"))
    world.set_rule(world.get_location("Gadget Watch"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Esteemed Mortal"), Has("Pizza Knight"))

    # Level Entrance Rules
    if world.options.item_levels:
        for level in LevelList:
            world.set_rule( world.get_entrance(level + " Entrance"), Has(level)  )
    else:
        for i in range(15):
            world.set_rule( world.get_entrance(LevelList[i] + " Entrance"), Has("Power Star", count = StarReqList[i]) )

    # Super Star Ultra
    # 1 - No Rule
    # 2 - No Rule
    # 3 - No Rule
    world.set_rule(world.get_location("Super Star Ultra Star 4"), need_rope_cut)
    # 5 - No Rule
    world.set_rule(world.get_location("Super Star Ultra Star 6"), Has("Phasewalk"))
    world.set_rule(world.get_location("Super Star Ultra Star 7"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Super Star Ultra Star 8"), Has("Gadget Watch"))

    # Mario in Bikini Bottom
    # 1 - No Rule
    world.set_rule(world.get_location("Mario in Bikini Bottom Star 2"), HasAll("Cutter", "Bubble Hat"))
    world.set_rule(world.get_location("Mario in Bikini Bottom Star 4"), Has("Bubble Hat"))
    world.set_rule(world.get_location("Mario in Bikini Bottom Star 5"), Has("Helmet & Drill"))
    world.set_rule(world.get_location("Mario in Bikini Bottom Star 6"), Has("Pizza Knight"))
    world.set_rule(world.get_location("Mario in Bikini Bottom Star 7"), Has("Phasewalk"))
    # 8 - No Rule

    # Piranha Pit
    world.set_rule(world.get_location("Piranha Pit Star 1"), Has("Inkling"))
    # 2 - No Rule
    world.set_rule(world.get_location("Piranha Pit Star 3"), Has("Inkling"))
    world.set_rule(world.get_location("Piranha Pit Star 4"), Has("Bubble Hat"))
    # 5 - No Rule
    world.set_rule(world.get_location("Piranha Pit Star 6"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Piranha Pit Star 7"), Has("Helmet & Drill"))
    world.set_rule(world.get_location("Piranha Pit Star 8"), Has("Cutter"))

    # Mario Mushroom Havoc
    world.set_rule(world.get_location("Mario Mushroom Havoc Star 1"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Mario Mushroom Havoc Star 2"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Mario Mushroom Havoc Star 3"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Mario Mushroom Havoc Star 4"), HasAll("Shock Rocket", "Gadget Watch", "Helmet & Drill"))
    world.set_rule(world.get_location("Mario Mushroom Havoc Star 5"), Has("Cutter") & Has("Shock Rocket"))
    world.set_rule(world.get_location("Mario Mushroom Havoc Star 6"), Has("Aku Aku") & Has("Shock Rocket"))
    world.set_rule(world.get_location("Mario Mushroom Havoc Star 7"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Mario Mushroom Havoc Star 8"), Has("Shock Rocket") & Has("Cutter") & Has("Aku Aku"))

    # Opportunity
    world.set_rule(world.get_location("Opportunity Star 1"), Has("Phasewalk"))
    # 2 - No Rule
    world.set_rule(world.get_location("Opportunity Star 3"), Has("HM Fly"))
    world.set_rule(world.get_location("Opportunity Star 4"), Has("HM Fly"))
    # 5 - No Rule
    world.set_rule(world.get_location("Opportunity Star 6"), Has("HM Fly"))
    world.set_rule(world.get_location("Opportunity Star 7"), Has("Doom Shotgun"))
    # 8 - No Rule

    # Bioshock Rapture
    # 1 - No Rule
    # 2 - No Rule
    world.set_rule(world.get_location("Bioshock Rapture Star 3"), Has("Helmet & Drill"))
    world.set_rule(world.get_location("Bioshock Rapture Star 4"), HasAll("Helmet & Drill", "Shock Rocket", "Phasewalk"))
    world.set_rule(world.get_location("Bioshock Rapture Star 5"), HasAll("Helmet & Drill", "Phasewalk", "Inkling"))
    world.set_rule(world.get_location("Bioshock Rapture Star 6"), Has("Helmet & Drill"))
    world.set_rule(world.get_location("Bioshock Rapture Star 7"), Has("Helmet & Drill"))
    world.set_rule(world.get_location("Bioshock Rapture Star 8"), Has("Cutter"))

    # Beyond the Cursed Pizza
    # 1 - No Rule
    world.set_rule(world.get_location("Beyond the Cursed Pizza Star 2"), Has("Pizza Knight"))
    world.set_rule(world.get_location("Beyond the Cursed Pizza Star 3"), HasAll("Pizza Knight", "HM Fly"))
    world.set_rule(world.get_location("Beyond the Cursed Pizza Star 4"), Has("Pizza Knight"))
    world.set_rule(world.get_location("Beyond the Cursed Pizza Star 5"), HasAll("Pizza Knight", "Dash Booster"))
    world.set_rule(world.get_location("Beyond the Cursed Pizza Star 6"), Has("Pizza Knight"))
    world.set_rule(world.get_location("Beyond the Cursed Pizza Star 8"), HasAll("Pizza Knight", "Dash Booster"))

    # Mario New Mecca
    world.set_rule(world.get_location("Mario New Mecca Star 1"), Has("Chronos"))
    world.set_rule(world.get_location("Mario New Mecca Star 2"), Has("Pizza Knight") & Has("Chronos"))
    world.set_rule(world.get_location("Mario New Mecca Star 3"), Has("Chronos"))
    world.set_rule(world.get_location("Mario New Mecca Star 4"), Has("Shock Rocket") & Has("Chronos"))
    world.set_rule(world.get_location("Mario New Mecca Star 5"), Has("Chronos"))
    world.set_rule(world.get_location("Mario New Mecca Star 6"), Has("Chronos"))
    world.set_rule(world.get_location("Mario New Mecca Star 7"), Has("Phasewalk") & Has("Chronos"))
    world.set_rule(world.get_location("Mario New Mecca Star 8"), Has("Chronos"))

    # DOOM
    world.set_rule(world.get_location("DOOM Star 1"), Has("Doom Shotgun") & Has("Blue Skull Key"))
    world.set_rule(world.get_location("DOOM Star 2"), Has("Doom Shotgun") & Has("Blue Skull Key"))
    world.set_rule(world.get_location("DOOM Star 3"), Has("Doom Shotgun") & Has("Blue Skull Key"))
    world.set_rule(world.get_location("DOOM Star 4"), Has("Doom Shotgun") & Has("Blue Skull Key"))
    world.set_rule(world.get_location("DOOM Star 5"), Has("Red Skull Key") & Has("Blue Skull Key"))
    world.set_rule(world.get_location("DOOM Star 6"), HasAll("Doom Shotgun", "Inkling") & Has("Blue Skull Key"))
    world.set_rule(world.get_location("DOOM Star 7"), Has("Doom Shotgun") & Has("Blue Skull Key"))
    world.set_rule(world.get_location("DOOM Star 8"), Has("Doom Shotgun") & Has("Blue Skull Key"))

    # From Russia With Love
    world.set_rule(world.get_location("From Russia With Love Star 1"), HasAll("Shock Rocket", "Gadget Watch"))
    world.set_rule(world.get_location("From Russia With Love Star 2"), HasAll("Gadget Watch", "Doom Shotgun", "Phasewalk"))
    world.set_rule(world.get_location("From Russia With Love Star 3"), HasAll("Doom Shotgun", "Gadget Watch"))
    world.set_rule(world.get_location("From Russia With Love Star 4"), Has("Gadget Watch"))
    # 5 - No Rule
    world.set_rule(world.get_location("From Russia With Love Star 6"), HasAll("Gadget Watch", "Inkling"))
    world.set_rule(world.get_location("From Russia With Love Star 7"), Has("Boat Key"))
    world.set_rule(world.get_location("From Russia With Love Star 8"), HasAll("Gadget Watch", "Shock Rocket"))

    # Ecruteak City
    world.set_rule(world.get_location("Ecruteak City Star 1"), Has("HM Fly"))
    world.set_rule(world.get_location("Ecruteak City Star 1"), Has("Inkling"))
    world.set_rule(world.get_location("Ecruteak City Star 3"), HasAll("Pizza Knight", "HM Fly", "Chronos"))
    world.set_rule(world.get_location("Ecruteak City Star 4"), HasAll("Helmet & Drill", "Pizza Knight"))
    world.set_rule(world.get_location("Ecruteak City Star 5"), Has("HM Fly"))
    world.set_rule(world.get_location("Ecruteak City Star 6"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Ecruteak City Star 7"), HasAll("Gadget Watch", "HM Fly"))
    world.set_rule(world.get_location("Ecruteak City Star 8"), HasAll("Gadget Watch", "HM Fly") & Has("Shock Rocket") & HasAll("Helmet & Drill", "Pizza Knight") & Has("Chronos") & Has("Inkling"))

    # N-Sanity Island
    world.set_rule(world.get_location("N-Sanity Island Star 1"), Has("Aku Aku"))
    #2 - No Rule
    #3 - No Rule
    world.set_rule(world.get_location("N-Sanity Island Star 4"), Has("HM Fly"))
    world.set_rule(world.get_location("N-Sanity Island Star 5"), Has("Helmet & Drill"))
    world.set_rule(world.get_location("N-Sanity Island Star 6"), HasAll("Doom Shotgun", "Phasewalk"))
    world.set_rule(world.get_location("N-Sanity Island Star 7"), Has("Aku Aku"))
    world.set_rule(world.get_location("N-Sanity Island Star 8"), Has("Aku Aku"))

    cross_initial_twd_gap = Has("Chronos") | Has("Bubble Hat")

    # The Walking Dead: Saints, Sinners, & Mario
    world.set_rule(world.get_location("The Walking Dead: Saints, Sinners, & Mario Star 1"), Has("Pizza Knight") & cross_initial_twd_gap)
    world.set_rule(world.get_location("The Walking Dead: Saints, Sinners, & Mario Star 2"), Has("Esteemed Mortal") & cross_initial_twd_gap)
    world.set_rule(world.get_location("The Walking Dead: Saints, Sinners, & Mario Star 3"), Has("Gadget Watch") & cross_initial_twd_gap)
    world.set_rule(world.get_location("The Walking Dead: Saints, Sinners, & Mario Star 4"), Has("Gadget Watch") & cross_initial_twd_gap)
    world.set_rule(world.get_location("The Walking Dead: Saints, Sinners, & Mario Star 5"), Has("Helmet & Drill") & cross_initial_twd_gap)
    world.set_rule(world.get_location("The Walking Dead: Saints, Sinners, & Mario Star 6"), Has("Doom Shotgun") & cross_initial_twd_gap)
    world.set_rule(world.get_location("The Walking Dead: Saints, Sinners, & Mario Star 7"), HasAll("Inkling", "Doom Shotgun") & cross_initial_twd_gap)
    world.set_rule(world.get_location("The Walking Dead: Saints, Sinners, & Mario Star 8"), HasAll("Inkling", "Shock Rocket") & cross_initial_twd_gap)

    # Mario in Hamsterball
    # 1 - No Rule
    # 2 - No Rule
    # 3 - No Rule
    world.set_rule(world.get_location("Mario in Hamsterball Star 4"), Has("HM Fly"))
    world.set_rule(world.get_location("Mario in Hamsterball Star 6"), Has("HM Fly"))
    world.set_rule(world.get_location("Mario in Hamsterball Star 7"), Has("HM Fly"))
    world.set_rule(world.get_location("Mario in Hamsterball Star 8"), Has("Hamster Ball"))

    # Environmental Station M
    world.set_rule(world.get_location("Environmental Station M Star 1"), Has("Dash Booster") | Has("HM Fly"))
    world.set_rule(world.get_location("Environmental Station M Star 2"), Has("Dash Booster"))
    world.set_rule(world.get_location("Environmental Station M Star 3"), Has("Pizza Knight"))
    # 4 - No Rule
    world.set_rule(world.get_location("Environmental Station M Star 5"), Has("Dash Booster"))
    world.set_rule(world.get_location("Environmental Station M Star 6"), Has("Dash Booster"))
    world.set_rule(world.get_location("Environmental Station M Star 7"), HasAll("Aku Aku", "Dash Booster"))
    world.set_rule(world.get_location("Environmental Station M Star 8"), HasAll("Helmet & Drill", "Shock Rocket"))


    # Misc Rules
    world.set_rule(world.get_location("Red Skull Key"), Has("Blue Skull Key"))
    world.set_rule(world.get_location("Boat Key"), Has("Shock Rocket"))
    world.set_rule(world.get_location("Metaxy Isles Red Coin Star"), Has("Doom Shotgun"))

    # Rule to complete game
    world.set_completion_rule(Has("Power Star", count = world.options.stars_to_win.value ) & Has("Atreus' Artifact") &

    # All abilities required to beat centrum omnium ()
    Has("Pizza Knight") & Has("Bubble Hat") & Has("Aku Aku") & Has("Phasewalk") & Has("Shock Rocket")
    & Has("HM Fly") & Has("Inkling") & Has("Hamster Ball") & Has("Gadget Watch") & need_rope_cut)



    # (And by extension, the centrum omnium red coins)
    world.set_rule(world.get_location("Centrum Omnium Red Coin Star"), Has("Power Star", count = world.options.stars_to_win.value ) & Has("Atreus' Artifact") &

    # All abilities required to beat centrum omnium only
    Has("Pizza Knight") & Has("Bubble Hat") & Has("Aku Aku") & Has("Phasewalk") & Has("Shock Rocket")
    & Has("HM Fly") & Has("Inkling") & Has("Hamster Ball") & Has("Gadget Watch") )
