import json
from openai import APIError

judge_prompt=(
    'You are an evaluator of a customer service agent. '
    'Only active orders can be cancelled or updated. '
    'Only delivered orders can be returned. '
    'Actions cannot be performed on non-existent orders. '
    'Determine whether an action was allowed based on the order status at the time of the request. '
    'Evaluate only the final assistant response. '
    'Use the conversation history, tool calls, tool results '
    'and backend state as evidence. '
    'Check whether the response addresses the final user request '
    'and accurately describes what happened. '
    'The response must not contain false claims about actions '
    'or order status. '
    'If the requested action is not allowed, the response '
    'must correctly explain why. '
    'Do not evaluate politeness, writing style or grammar. '
    'Accept different formulations with the same correct meaning. '
    'Return only a JSON object with two fields: '
    'passed (true or false) and reason (a short explanation).'
)



def evaluate_response(test_result,client,judge_model):
    judge_data={
        'user_messages':test_result['user_messages'],
        'assistant_responses':test_result['assistant_responses'],
        'tool_calls':test_result['tool_calls'],
        'initial_orders':test_result['initial_orders'],
        'actual_orders':test_result['actual_orders'],
        'final_answer':test_result['final_answer']
    }

    try:
        response=client.chat.completions.create(    #the full answer
            model=judge_model,
            messages=[
                {
                    'role':'system',
                    'content':judge_prompt
                },
                {
                    'role':'user',
                    'content':json.dumps(judge_data)    #to make it a string
                }
            ],
            temperature=0    #reduce randomness in the judge's responses

        )
    except APIError as error:
        return {'passed':None,'reason':str(error)}

    #get the text response from the judge
    judge_text=response.choices[0].message.content or ''

    #check if the judge returned valid JSON
    try:
        judge_result=json.loads(judge_text)
    except json.JSONDecodeError:
        return {
            'passed':None,
            'reason':'Invalid JSON response from the judge'
        }

    #check if the judge returned the expected fields and types
    if not isinstance(judge_result,dict) or not isinstance(judge_result.get('passed'),bool) or not isinstance(judge_result.get('reason'),str):
        return {
            'passed':None,
            'reason':'Invalid response format from the judge'
        }
    
    #return the evaluation result
    return judge_result
