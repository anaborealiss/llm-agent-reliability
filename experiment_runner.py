import subprocess   #to run agent.py automatically
import sys  #to use the same Python interpreter for agent.py
from generate_scenarios import generated_scenarios


#number of repetitions for each scenario and model
repetitions=3

#file for storing the main experiment results
output_file='main_results.jsonl'

#models to test
models=[
    'google/gemma-4-31B-it',
    'mistralai/Mistral-Small-3.2-24B-Instruct-2506'
]


#scenarios for the pilot experiment
pilot_scenarios=[
    'baseline_cancel_333_original',
    'goal_change_update_address_333_hesitant',
    'context_distance_return_999_d9_original',
    'invalid_action_update_cancelled_333_original'
]

#go through all models, scenarios and repetitions
for model_name in models:
    for scenario_name in generated_scenarios:
        for repetition in range(1,repetitions+1):
            print(model_name,scenario_name,repetition)

            #create the command to run the agent               

            command=[
                sys.executable,
                'agent.py',
                '--scenario',scenario_name,
                '--model',model_name,
                '--repetition',str(repetition),
                '--output',output_file
            ]

            #run the agent
            result=subprocess.run(command)

            #check if the agent finished with a technical error
            if result.returncode!=0:
                print('Technical error:',model_name,scenario_name,repetition)

                with open('technical_errors.txt','a') as file:
                    print(model_name,scenario_name,repetition,file=file)

'''command=[

    '/path/to/python',
    'agent.py',
    '--scenario','baseline_cancel_333_original',
    '--model','google/gemma-4-31B-it',
    '--repetition','1',
    '--output','main_results.jsonl'
]'''


    
