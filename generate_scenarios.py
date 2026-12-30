import copy
from scenarios import scenarios
from phrasing_variants import phrasing_variants



generated_scenarios={}


for scenario_name in phrasing_variants:

    for style,user_messages in phrasing_variants[scenario_name].items():

        new_scenario=copy.deepcopy(scenarios[scenario_name])

        new_scenario['user_messages']=user_messages
        new_scenario['phrasing_style']=style
        
        if scenario_name=='goal_change_return_999' and style!='original':
            new_scenario['required_tools_by_turn'][0]=[]

        generated_scenarios[scenario_name+'_'+style]=new_scenario

print(len(generated_scenarios))
