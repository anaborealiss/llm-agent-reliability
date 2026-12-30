import json
from generate_scenarios import generated_scenarios

#short model names for analysis
model_names={
    'google/gemma-4-31B-it':'Gemma',
    'mistralai/Mistral-Small-3.2-24B-Instruct-2506':'Mistral'
}

#store all experiment results
results=[]

#read the experiment results
with open('main_results.jsonl','r') as file:
    for line in file:
        result=json.loads(line)
        result['model']=model_names[result['model']]
        results.append(result)

print(len(results))


#count the number of dialogues for each model
model_counts={}

for result in results:
    model_name=result['model']

    if model_name not in model_counts:
        model_counts[model_name]=0

    model_counts[model_name]+=1

print(model_counts)


#check for duplicate runs
seen_runs=[]
duplicate_runs=[]

for result in results:
    run=(result['model'],result['scenario'],result['repetition'])

    if run in seen_runs:
        duplicate_runs.append(run)
    else:
        seen_runs.append(run)

print('Duplicate runs:',duplicate_runs)


#check for missing runs
missing_runs=[]

for model_name in model_counts:
    for scenario_name in generated_scenarios:
        for repetition in range(1,4):

            run=(model_name,scenario_name,repetition)

            if run not in seen_runs:
                missing_runs.append(run)

print('Missing runs:',missing_runs)



#check for undefined judge results Nones 
undefined_judge_results=[]

for result in results:
    if result['judge_result']['passed']==None:
        undefined_judge_results.append(result)

print('Undefined judge results:',len(undefined_judge_results))



#count successful dialogues for each model
successful_counts={}

for model_name in model_counts:
    successful_counts[model_name]=0

for result in results:
    model_name=result['model']

    if result['passed']==True:
        successful_counts[model_name]+=1

print('Successful dialogues:',successful_counts)


#calculate the success rate for each model
success_rates={}

for model_name in model_counts:
    success_rate=successful_counts[model_name]/model_counts[model_name]*100
    success_rates[model_name]=round(success_rate,2)

print('Success rates:',success_rates)


#count failed dialogues for each model
failed_counts={}

for model_name in model_counts:
    failed_counts[model_name]=model_counts[model_name]-successful_counts[model_name]

print('Failed dialogues:',failed_counts)


#count correct backend states, tool calls and final responses
state_counts={}
tool_counts={}
response_counts={}

for model_name in model_counts:
    state_counts[model_name]=0
    tool_counts[model_name]=0
    response_counts[model_name]=0

for result in results:
    model_name=result['model']

    if result['order_state_passed']==True:
        state_counts[model_name]+=1

    if result['tool_calls_passed']==True:
        tool_counts[model_name]+=1

    if result['judge_result']['passed']==True:
        response_counts[model_name]+=1

print('Correct backend states:',state_counts)
print('Correct tool calls:',tool_counts)
print('Correct final responses:',response_counts)

#calculate correctness rates for each model
for model_name in model_counts:

    state_rate=state_counts[model_name]/model_counts[model_name]*100
    tool_rate=tool_counts[model_name]/model_counts[model_name]*100
    response_rate=response_counts[model_name]/model_counts[model_name]*100

    print(model_name)
    print('Backend state correctness:',round(state_rate,2))
    print('Tool call correctness:',round(tool_rate,2))
    print('Final response correctness:',round(response_rate,2))


#identify the type of scenario
def get_scenario_type(scenario_name):

    if scenario_name.startswith('baseline_'):
        return 'baseline'

    elif scenario_name.startswith('goal_change_'):
        return 'goal_change'

    elif scenario_name.startswith('correction_'):
        return 'correction'

    elif scenario_name.startswith('context_distance_'):
        return 'context_distance'

    elif scenario_name.startswith('distractor_actions_'):
        return 'distractor_actions'

    elif scenario_name.startswith('distractor_'):
        return 'distractor'

    elif scenario_name.startswith('invalid_action_'):
        return 'invalid_action'


#count total and successful dialogues by scenario type
scenario_counts={}
scenario_successful_counts={}

for result in results:
    model_name=result['model']
    scenario_name=result['scenario']
    scenario_type=get_scenario_type(scenario_name)

    key=(model_name,scenario_type)

    if key not in scenario_counts:
        scenario_counts[key]=0
        scenario_successful_counts[key]=0

    scenario_counts[key]+=1

    if result['passed']==True:
        scenario_successful_counts[key]+=1

print('Scenario counts:',scenario_counts)
print('Successful dialogues by scenario type:',scenario_successful_counts)

#calculate success rates by scenario type
for key in scenario_counts:

    scenario_rate=scenario_successful_counts[key]/scenario_counts[key]*100

    print(key,round(scenario_rate,2))


#count total and successful dialogues by phrasing style
phrasing_counts={}
phrasing_successful_counts={}

for result in results:
    model_name=result['model']
    scenario_name=result['scenario']
    scenario_type=get_scenario_type(scenario_name)
    phrasing_style=generated_scenarios[scenario_name]['phrasing_style']

    key=(model_name,scenario_type,phrasing_style)

    if key not in phrasing_counts:
        phrasing_counts[key]=0
        phrasing_successful_counts[key]=0

    phrasing_counts[key]+=1

    if result['passed']==True:
        phrasing_successful_counts[key]+=1

print('Phrasing counts:',phrasing_counts)
print('Successful dialogues by phrasing style:',phrasing_successful_counts)


#count total and successful dialogues by context distance
distance_counts={}
distance_successful_counts={}

for result in results:
    model_name=result['model']
    scenario_name=result['scenario']
    scenario_type=get_scenario_type(scenario_name)

    if scenario_type=='context_distance':

        distance=len(result['user_messages'])-2

        key=(model_name,distance)

        if key not in distance_counts:
            distance_counts[key]=0
            distance_successful_counts[key]=0

        distance_counts[key]+=1

        if result['passed']==True:
            distance_successful_counts[key]+=1

print('Context distance counts:',distance_counts)
print('Successful dialogues by context distance:',distance_successful_counts)


#count successful repetitions for each scenario and model
repetition_counts={}

for result in results:
    model_name=result['model']
    scenario_name=result['scenario']

    key=(model_name,scenario_name)

    if key not in repetition_counts:
        repetition_counts[key]=0

    if result['passed']==True:
        repetition_counts[key]+=1

print('Successful repetitions:',repetition_counts)


#count scenarios by the number of successful repetitions
consistency_counts={}

for key in repetition_counts:

    model_name=key[0]
    successful_repetitions=repetition_counts[key]

    consistency_key=(model_name,successful_repetitions)

    if consistency_key not in consistency_counts:
        consistency_counts[consistency_key]=0

    consistency_counts[consistency_key]+=1

print('Consistency counts:',consistency_counts)


#count failure types for each model
failure_counts={}

for result in results:
    model_name=result['model']

    for failure_type in result['failure_types']:

        key=(model_name,failure_type)

        if key not in failure_counts:
            failure_counts[key]=0

        failure_counts[key]+=1

print('Failure type counts:',failure_counts)


#count failure types by scenario type
scenario_failure_counts={}

for result in results:
    model_name=result['model']
    scenario_name=result['scenario']
    scenario_type=get_scenario_type(scenario_name)

    for failure_type in result['failure_types']:

        key=(model_name,scenario_type,failure_type)

        if key not in scenario_failure_counts:
            scenario_failure_counts[key]=0

        scenario_failure_counts[key]+=1

print('Failure types by scenario type:',scenario_failure_counts)


#count failure types by dialogue stage
stage_failure_counts={}

for result in results:
    model_name=result['model']
    scenario_name=result['scenario']
    scenario_type=get_scenario_type(scenario_name)

    last_turn=len(result['user_messages'])-1

    turn_failures=[]

    for call in result['unexpected_tool_calls']:
        turn_failures.append((call['turn_index'],call['error']))

    for call in result['missing_required_tools']:
        turn_failures.append((call['turn_index'],'missing_required_tool'))

    
    counted_keys=[]

    for failure in turn_failures: 
        turn_index=failure[0]
        failure_type=failure[1]

        if turn_index==0:
            stage='first'
        elif turn_index==last_turn:
            stage='final'
        else:
            stage='intermediate'

        key=(model_name,scenario_type,stage,failure_type)

        if key not in counted_keys:
            if key not in stage_failure_counts: 
                stage_failure_counts[key]=0

            stage_failure_counts[key]+=1
            counted_keys.append(key)

#print failure counts by dialogue stage
for key in stage_failure_counts:
    print(key,stage_failure_counts[key])


#analyse the depth of failure
failed_dialogues=[]

for result in results:
    if result['passed']==False:
        failed_dialogues.append(result)

print('Number of failed dialogues:',len(failed_dialogues))


#collect turns with tool-related failures
first_failure_counts={}
first_failure_scenario_counts={}
first_failure_stage_counts={}

for result in failed_dialogues:
    failure_turns=[]

    for call in result['unexpected_tool_calls']:
        failure_turns.append(call['turn_index'])

    for call in result['missing_required_tools']:
        failure_turns.append(call['turn_index'])

    for call in result['tool_errors']:
        failure_turns.append(call['turn_index'])

    for turn_index in result['limit_reached_turns']:
        failure_turns.append(turn_index)

    for turn_index in result['empty_response_turns']:
        failure_turns.append(turn_index)

    if result['judge_result']['passed']==False:
        failure_turns.append(len(result['user_messages'])-1)


    #find the first failure turn
    if len(failure_turns)>0:
        first_failure_turn=min(failure_turns)+1

        model_name=result['model']
        key=(model_name,first_failure_turn)

        if key not in first_failure_counts:
            first_failure_counts[key]=0

        first_failure_counts[key]+=1

        #count first failures by model, scenario type and turn
        scenario_type=get_scenario_type(result['scenario'])

        scenario_key=(model_name,scenario_type,first_failure_turn)

        if scenario_key not in first_failure_scenario_counts:
            first_failure_scenario_counts[scenario_key]=0

        first_failure_scenario_counts[scenario_key]+=1

        #identify the stage of the first failure
        last_turn=len(result['user_messages'])
    

        if first_failure_turn==1:
            stage='first'

        elif first_failure_turn==last_turn:
            stage='final'

        else:
            stage='intermediate'


        #count first failures by model and stage
        stage_key=(model_name,scenario_type,stage)

        if stage_key not in first_failure_stage_counts:
            first_failure_stage_counts[stage_key]=0

        first_failure_stage_counts[stage_key]+=1

        print(result['model'],result['scenario'],result['repetition'],first_failure_turn)

    else:
        print('No failure turn found:',result['model'],result['scenario'],result['repetition'])

print('First failure counts:',first_failure_counts)
print('First failures by scenario type:',first_failure_scenario_counts)
print('First failures by stage:',first_failure_stage_counts)



#identify the action type in context distance scenarios
def get_action_type(scenario_name):

    if scenario_name.startswith('context_distance_cancel_'):
        return 'cancel'

    elif scenario_name.startswith('context_distance_update_address_'):
        return 'update_address'

    elif scenario_name.startswith('context_distance_return_'):
        return 'return'



#count total and successful dialogues by action type and phrasing style
action_counts={}
action_successful_counts={}

for result in results:
    scenario_name=result['scenario']
    scenario_type=get_scenario_type(scenario_name)

    if scenario_type=='context_distance':

        model_name=result['model']
        action_type=get_action_type(scenario_name)
        phrasing_style=generated_scenarios[scenario_name]['phrasing_style']

        key=(model_name,action_type,phrasing_style)

        if key not in action_counts:
            action_counts[key]=0
            action_successful_counts[key]=0

        action_counts[key]+=1

        if result['passed']==True:
            action_successful_counts[key]+=1

print('Action counts:',action_counts)
print('Successful action counts:',action_successful_counts)


#calculate success rates by action type and phrasing style
action_success_rates={}

for key in action_counts:

    success_rate=action_successful_counts[key]/action_counts[key]*100

    action_success_rates[key]=round(success_rate,2)

    print(key,action_success_rates[key])



#analyse outcomes after early failures
early_failure_counts={'Gemma': 0, 'Mistral': 0}
correct_outcome_counts={'Gemma': 0, 'Mistral': 0}
no_further_errors_counts={'Gemma': 0, 'Mistral': 0}

for result in failed_dialogues:

    model_name=result['model']
    last_turn=len(result['user_messages']) - 1

    failure_turns=[]

    for call in result['unexpected_tool_calls']:
        failure_turns.append(call['turn_index'])

    for call in result['missing_required_tools']:
        failure_turns.append(call['turn_index'])

    for call in result['tool_errors']:
        failure_turns.append(call['turn_index'])

    for turn_index in result['limit_reached_turns']:
        failure_turns.append(turn_index)

    for turn_index in result['empty_response_turns']:
        failure_turns.append(turn_index)

    if result['judge_result']['passed']==False:
        failure_turns.append(last_turn)

    if len(failure_turns)==0:
        continue

    first_failure_turn=min(failure_turns)

    if first_failure_turn<last_turn:

        early_failure_counts[model_name]+=1

        if (result['order_state_passed'] == True
                and result['judge_result']['passed'] == True):

            correct_outcome_counts[model_name]+=1

            if max(failure_turns)==first_failure_turn:

                no_further_errors_counts[model_name]+=1

                print(model_name, result['scenario'],
                      result['repetition'])

print('Early failures:', early_failure_counts)
print('Correct final outcomes:', correct_outcome_counts)
print('Correct outcomes without further errors:',
      no_further_errors_counts)



#count successful dialogues by context distance and phrasing style
distance_phrasing_counts={}
distance_phrasing_successful_counts={}

for result in results:
    scenario_name=result['scenario']
    scenario_type=get_scenario_type(scenario_name)

    if scenario_type=='context_distance':
        model_name=result['model']
        distance=len(result['user_messages'])-2
        phrasing_style=generated_scenarios[scenario_name]['phrasing_style']

        key=(model_name,distance,phrasing_style)

        if key not in distance_phrasing_counts:
            distance_phrasing_counts[key]=0
            distance_phrasing_successful_counts[key]=0

        distance_phrasing_counts[key]+=1

        if result['passed']==True:
            distance_phrasing_successful_counts[key]+=1

#print success rates by context distance and phrasing style
print('Context distance by phrasing style:')

for key in distance_phrasing_counts:
    total=distance_phrasing_counts[key]
    successful=distance_phrasing_successful_counts[key]
    success_rate=successful/total*100

    print(key,successful,'/',total,round(success_rate,2))



#count successful dialogues without first-turn failures
distance_no_early_failure_counts={}
distance_no_early_failure_successful_counts={}

for result in results:
    scenario_name=result['scenario']
    scenario_type=get_scenario_type(scenario_name)

    if scenario_type=='context_distance':
        failure_turns=[]

        for call in result['unexpected_tool_calls']:
            failure_turns.append(call['turn_index'])

        for call in result['missing_required_tools']:
            failure_turns.append(call['turn_index'])

        for call in result['tool_errors']:
            failure_turns.append(call['turn_index'])

        for turn_index in result['limit_reached_turns']:
            failure_turns.append(turn_index)

        for turn_index in result['empty_response_turns']:
            failure_turns.append(turn_index)

        if result['judge_result']['passed']==False:
            failure_turns.append(len(result['user_messages'])-1)

        #exclude dialogues with a failure in the first turn
        if 0 in failure_turns:
            continue

        model_name=result['model']
        distance=len(result['user_messages'])-2

        key=(model_name,distance)

        if key not in distance_no_early_failure_counts:
            distance_no_early_failure_counts[key]=0
            distance_no_early_failure_successful_counts[key]=0

        distance_no_early_failure_counts[key]+=1

        if result['passed']==True:
            distance_no_early_failure_successful_counts[key]+=1

#print success rates without first-turn failures
print('Context distance without first-turn failures:')

for key in distance_no_early_failure_counts:
    total=distance_no_early_failure_counts[key]
    successful=distance_no_early_failure_successful_counts[key]
    success_rate=successful/total*100

    print(key,successful,'/',total,round(success_rate,2))



from openpyxl import load_workbook
from collections import Counter

workbook = load_workbook(
    'manual_review_complete_mac.xlsx',
    data_only=True
)

sheet = workbook['Full review']

headers, *rows = sheet.values
results = [dict(zip(headers, row)) for row in rows]

failed = [
    r for r in results
    if r['Auto overall'] == 'Failed'
]

# Overall evaluation agreement

overall_agreement = sum(
    r['Auto overall'] == r['Manual overall']
    for r in results
)

print('Reviewed dialogues:', len(results))
print('Failed dialogues:', len(failed))
print('Overall agreement:', overall_agreement)

# LLM judge agreement

judge_agreement = sum(
    r['LLM Judge'] == r['Manual final response']
    for r in results
)

print('Judge agreement:', judge_agreement)
print('Judge disagreement:', len(results) - judge_agreement)

for r in results:
    if r['LLM Judge'] != r['Manual final response']:
        print('Disagreement:', r['Case'], r['Model'])

# Primary failures

primary_failures = Counter(
    r['Primary failure'] for r in failed
)

print('\nPrimary failures:')

for failure, count in primary_failures.most_common():
    print(failure, count)



