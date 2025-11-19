from crdesigner.common.config.lanelet2_config import lanelet2_config
from crdesigner.map_conversion.map_conversion_interface import lanelet_to_commonroad
from crdesigner.map_conversion.map_conversion_interface import commonroad_to_opendrive
from crdesigner.common.file_writer import CRDesignerFileWriter, OverwriteExistingFile
from commonroad.planning.planning_problem import PlanningProblemSet
from commonroad.scenario.scenario import Tag

# input_path = "map/lanelet2_map.osm"
input_path = "map/mapping_example.osm"
commonroad_scenario_path = "map/commonroad_map.xml"

# convert lanelet/lanelet2 map to CommonRoad
lanelet2_config.adjacencies = False
lanelet2_config.left_driving = True
lanelet2_config.autoware = True
lanelet2_config.use_local_coordinates = True
scenario = lanelet_to_commonroad(str(input_path), lanelet2_conf=lanelet2_config)
writer = CRDesignerFileWriter(
    scenario=scenario,
    planning_problem_set=PlanningProblemSet(),
    author="Sebastian Maierhofer",
    affiliation="TIER IV.inc",
    source="CommonRoad Scenario Designer",
    tags={Tag.URBAN},
)

writer.write_to_file(commonroad_scenario_path, OverwriteExistingFile.ALWAYS)
commonroad_to_opendrive(commonroad_scenario_path, "map/opendrive_map.xodr")
