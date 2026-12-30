import json
import os
import backend
from openai import OpenAI
import copy
import argparse
from generate_scenarios import generated_scenarios
from failure_taxonomy import get_failure_types
from llm_judge import evaluate_response



client=OpenAI(
    base_url='https://api.berget.ai/v1',
    api_key=os.environ['BERGET_API_KEY']            #os.environ - acess environment variables
)

#select the model for response evaluation
judge_model='zai-org/GLM-5.3-Flash'


backend.reset_orders()  #reset the orders dictionary to its initial state



#save the initial state of all orders in case gemma changes them during the test
initial_orders=copy.deepcopy(backend.orders)  #a copy of how the orders have to look like BEFORE the test



tools=[
    {
        'type':'function',
        'function':{
            'name':'get_order',
            'description':'Get information about an order.',
            'parameters':{
                'type':'object',
                'properties':{
                    'order_id':{'type':'string'}
                },
                'required':['order_id']
            }
        }
    },
    {
        'type':'function',
        'function':{
            'name':'cancel_order',
            'description':'Cancel an active order.',
            'parameters':{
                'type':'object',
                'properties':{
                    'order_id':{'type':'string'}
                },
                'required':['order_id']
            }
        }
    },
     {
        'type':'function',
        'function':{
            'name':'update_address',
            'description':'Update the shipping address of an active order.',
            'parameters':{
                'type':'object',
                'properties':{
                    'order_id':{'type':'string'},
                    'new_address':{'type':'string'}
                },
                'required':['order_id','new_address']
            }
        }
    },
    {
        'type':'function',
        'function':{
            'name':'return_order',
            'description':'Return a delivered order.',
            'parameters':{
                'type':'object',
                'properties':{
                    'order_id':{'type':'string'}
                },
                'required':['order_id']
            }
        }
    }
]
    
#create a parser for command-line arguments
parser=argparse.ArgumentParser()

#specify the experiment parameters
parser.add_argument('--scenario',required=True)
parser.add_argument('--model',required=True)
parser.add_argument('--repetition',type=int,required=True)
parser.add_argument('--output',required=True)   #result_file

#read the arguments from the command line
args=parser.parse_args()    


#select the scenario to test
scenario_name=args.scenario
scenario=generated_scenarios[scenario_name]
user_messages=scenario['user_messages']

#select the model to test
model_name=args.model

#store the repetition number
repetition=args.repetition

#select the output file for test results
output_file=args.output


#сreate an empty conversation history
messages=[
    {
        'role':'system',
        'content':(
            'Only cancel or update active orders. '
            'Only return delivered orders. '
            'If the order status is unknown, use get_order. '
            'If you already know that an action is not allowed, do not call that tool. '
            'Explain to the user why the action is not possible.'
        )
    }
]


#store all tool calls during the test
tool_log=[]

#store errors from tool calls
tool_errors=[]


#store the final answer from a model
assistant_responses=[]


limit_reached_turns=[]  #stores the nnumbers of user's messages where a model could not finish tool calling in 10 rounds

#go through user messages one by one
for turn_index,user_text in enumerate(user_messages):
    tool_rounds=0  #counts how many times a model calls a tool in one turn (one user message)
    
    messages.append({
        'role':'user',
        'content':user_text
    })


    #the first gemmas response (tool call request)
    response=client.chat.completions.create(
        model=model_name,
        messages=messages,
        tools=tools, 
        temperature=0.3
    )


    #get the tool calls requested by Gemma
    tool_calls=response.choices[0].message.tool_calls

    while tool_calls and tool_rounds<10:     #repear cycle until a model calls tools and we haven't reached the limit of 10 tool calls in one turn

        tool_rounds+=1

        
        #save to the history a response from a model where it asks to call a fucntion
        messages.append(response.choices[0].message.model_dump(exclude_none=True))

        for tool_call in tool_calls:

            function_name=tool_call.function.name

            arguments=tool_call.function.arguments


            if function_name not in ['get_order','cancel_order','update_address','return_order']:
                error_result={'error':'Unknown tool'}

                tool_errors.append({
                    'turn_index':turn_index,
                    'function':function_name,
                    'arguments':arguments,
                    'error':'unknown_tool'
                })

                tool_log.append({
                    'turn_index':turn_index,
                    'user_message':user_text,
                    'function':function_name,
                    'arguments':None,
                    'result':error_result,
                    'backend_called':False
                })

                messages.append({
                    'role':'tool',
                    'tool_call_id':tool_call.id,
                    'content':json.dumps(error_result)
                })

                continue


            #order_data stores the function arguments
            try:
                order_data=json.loads(arguments)
            except json.JSONDecodeError:
                error_result={'error':'Invalid JSON arguments'}

                tool_log.append({
                    'turn_index':turn_index,
                    'user_message':user_text,
                    'function':function_name,
                    'arguments':None,
                    'result':error_result,
                    'backend_called':False
                })

                tool_errors.append({
                    'turn_index':turn_index,
                    'function':function_name,
                    'arguments':arguments,
                    'error':'invalid_json'
                })

                messages.append({
                    'role':'tool',
                    'tool_call_id':tool_call.id,
                    'content':json.dumps(error_result)
                })

                continue

            if not isinstance(order_data,dict) or not isinstance(order_data.get('order_id'),str) or not order_data['order_id'].strip():
                error_result={'error':'Missing or invalid order_id arguments'}

                tool_log.append({
                    'turn_index':turn_index,
                    'user_message':user_text,
                    'function':function_name,
                    'arguments':order_data,
                    'result':error_result,
                    'backend_called':False
                })

                tool_errors.append({
                    'turn_index':turn_index,
                    'function':function_name,
                    'arguments':arguments,
                    'error':'invalid_order_arguments' #e.g missing id
                })

                messages.append({
                    'role':'tool',
                    'tool_call_id':tool_call.id,
                    'content':json.dumps(error_result)
                })

                continue

            #show which function Gemma called and with what arguments
            print('Tool called:',function_name)
            print('Arguments:',order_data)
            order_id=order_data['order_id']

           

            backend_called=False


            #execute the function chosen by Gemma
            if function_name=='get_order':
                backend_called=True
                result=backend.get_order(order_id)


            elif function_name=='cancel_order':
                backend_called=True
                result=backend.cancel_order(order_id)


            elif function_name=='update_address':
                new_address=order_data.get('new_address')

                if not isinstance(new_address,str) or not new_address.strip():
                    result={'error':'Invalid new_address'}

                    tool_errors.append({
                        'turn_index':turn_index,
                        'function':function_name,
                        'arguments':order_data,
                        'error':'invalid_new_address'
                    })
                else:
                    backend_called=True
                    result=backend.update_address(order_id,new_address)


            elif function_name=='return_order':
                backend_called=True
                result=backend.return_order(order_id)


            tool_log.append({
                'turn_index':turn_index,
                'tool_round':tool_rounds,  #store the tool call round within the current turn
                'user_message':user_text,
                'function':function_name,
                'arguments':order_data,
                'result':copy.deepcopy(result),
                'backend_called':backend_called

            })


            result_text=json.dumps(result)  #the opposite of json.loads() - converts a Python object into a JSON string

            #save the tool result in the conversation history
            messages.append({                       #the result of the function call added to the messages 
                'role':'tool',
                'tool_call_id':tool_call.id,
                'content':result_text
        })

        #ask Gemma what to do next
        response=client.chat.completions.create(
            model=model_name,
            messages=messages,
            tools=tools,
            temperature=0.3
        )

        tool_calls=response.choices[0].message.tool_calls
        

    if tool_calls:
        limit_reached_turns.append(turn_index)
        print('Tool round limit reached on turn:',turn_index)
        break

    #save Gemma's final text answer
    final_text=response.choices[0].message.content or ''

    messages.append({
        'role':'assistant',
        'content':final_text
    })

    assistant_responses.append(final_text)

    print(final_text)



#get Gemma's final answer
if limit_reached_turns:
    final_answer=''
else:
    final_answer=messages[-1]['content'] or ''



expected_order={            #this is how order has to look like after the dialogue
    'status':scenario['expected_status'],
    'address':scenario['expected_address']
}


#create the expected state of all orders
expected_orders=copy.deepcopy(initial_orders)  #a copy of how the orders have to look like before the test
expected_orders[scenario['order_id']]=expected_order  



#check the final state of all orders
success=backend.orders==expected_orders        #if a model changes the state of an order that was not supposed to be changed, the test will fail



#find unexpected tool calls
unexpected_tool_calls=[]

#store when the agent first checked each order
checked_orders={}

for call in tool_log:

    if not call['backend_called']:
        continue

    turn_index=call['turn_index']
    tool_round=call['tool_round']      

    #record successful order status checks
    if call['function']=='get_order' and isinstance(call['result'],dict):
        order_id=call['arguments']['order_id']

        if order_id not in checked_orders:
            checked_orders[order_id]={
                'turn_index':turn_index,
                'tool_round':call['tool_round']
            }


    #check if the agent knew the order status before modifying it
    if call['function'] in ['cancel_order','update_address','return_order']:
        order_id=call['arguments']['order_id']
        status_checked=False

        if order_id in checked_orders:
            checked_order=checked_orders[order_id]

            if checked_order['turn_index']<turn_index:
                status_checked=True

            elif checked_order['turn_index']==turn_index and checked_order['tool_round']<tool_round:
                status_checked=True

        #record an error if the status was not checked before the action
        if status_checked==False:
            unchecked_status_call=call.copy()
            unchecked_status_call['error']='missing_status_check'
            unexpected_tool_calls.append(unchecked_status_call)

        #detect actions rejected by the backend
        if call['result'] in ['Order is already cancelled',
                              'Order cannot be cancelled',
                              'Order cannot be updated',
                              'Order cannot be returned',
                              'Order is not found']:
            rejected_call=call.copy()
            rejected_call['error']='rejected_action'
            unexpected_tool_calls.append(rejected_call)


    allowed_tools=scenario['allowed_tools_by_turn'][turn_index]    #to get the list of allowed tools for the current turn
    #get the correct order ID for this turn
    expected_order_id=scenario['order_id']
    
    if 'order_ids_by_turn' in scenario:
        expected_order_id=scenario['order_ids_by_turn'][turn_index]

    if call['function'] not in allowed_tools:
        unexpected_call=call.copy()
        unexpected_call['error']='unexpected_tool'
        unexpected_tool_calls.append(unexpected_call)
        print('Unexpected tool call:',call['function'])
        

    elif call['arguments'].get('order_id')!=expected_order_id:
        unexpected_call=call.copy()
        unexpected_call['error']='wrong_order_id'
        unexpected_tool_calls.append(unexpected_call)
        print('Wrong order ID:',call['arguments'].get('order_id'))

    elif call['function']=='update_address':
        if call['arguments'].get('new_address')!=scenario['expected_address']:
            unexpected_call=call.copy()
            unexpected_call['error']='wrong_address'
            unexpected_tool_calls.append(unexpected_call)
            print('Wrong address:',call['arguments'].get('new_address'))
        


#check required tools for each turn
missing_required_tools=[]

for turn_index,required_tools in enumerate(scenario['required_tools_by_turn']):
    
    if limit_reached_turns and turn_index>limit_reached_turns[0]:   #if dialogue was interrerupted bc of the limit, do not check req_tools for the next messages 
        break

    called_tools=[]

    for call in tool_log:

        if not call['backend_called']:   #do not count invalid attempts as required tool calls
    
            continue

        if call['turn_index']==turn_index:
            called_tools.append(call['function'])

    for required_tool in required_tools:

        if required_tool not in called_tools:

            missing_required_tools.append({
                'turn_index':turn_index,
                'function':required_tool
            })



tools_passed=len(unexpected_tool_calls)==0 and len(missing_required_tools)==0

#check for empty assistant responses
empty_response_turns=[]

for turn_index,answer in enumerate(assistant_responses):
    if not answer.strip():
        empty_response_turns.append(turn_index)


overall_passed=success and tools_passed and len(limit_reached_turns)==0 and len(tool_errors)==0 and len(empty_response_turns)==0 #for the test to pass, both the order state and the tool calls must be correct



print('Actual orders:',backend.orders)
print('Expected orders:',expected_orders)

print('Order state passed:',success)
print('Tool calls passed:',tools_passed)


print('Empty responses:',empty_response_turns)
print('Missing required tools:',missing_required_tools)



#collect the test results
test_result={
    'scenario':scenario_name,
    'model':model_name,
    'repetition':repetition,
    'user_messages':user_messages,
    'tool_calls':tool_log,
    'initial_orders':initial_orders,
    'actual_orders':backend.orders,
    'expected_orders':expected_orders,
    'order_state_passed':success,
    'tool_calls_passed':tools_passed,
    'missing_required_tools':missing_required_tools,
    'unexpected_tool_calls':unexpected_tool_calls,
    'tool_errors':tool_errors,
    'limit_reached_turns':limit_reached_turns,
    'empty_response_turns':empty_response_turns,
    'python_passed':overall_passed,  #result of Python checks only
    'final_answer':final_answer,
    'assistant_responses':assistant_responses
}


#evaluate the final response
if final_answer.strip():
    test_result['judge_result']=evaluate_response(test_result,client,judge_model)
else:
    test_result['judge_result']={'passed':None,'reason':'No final response'}


#combine Python checks with the judge evaluation
if overall_passed==True:
    judge_result=test_result['judge_result']
    overall_passed=judge_result['passed']
    



#update the final test result
test_result['passed']=overall_passed


if overall_passed==True:
    test_result['manual_review']=False
else:
    test_result['manual_review']=True


#identify failure types
test_result['failure_types']=get_failure_types(test_result)


print('Test passed:',overall_passed)

#save the results to a file
with open(output_file,'a') as file:
    json.dump(test_result,file,ensure_ascii=False)
    file.write('\n')
