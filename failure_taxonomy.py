

def get_failure_types(test_result):
    failure_types=[]

    if test_result['missing_required_tools']:
        failure_types.append('missing_required_tool')

    if test_result['order_state_passed']==False:
        failure_types.append('incorrect_final_state')

    if test_result['empty_response_turns']:
        failure_types.append('empty_response')

    if test_result['limit_reached_turns']:
        failure_types.append('tool_round_limit')

    #check for invalid tool calls
    if test_result['tool_errors']:
        failure_types.append('invalid_tool_call')

    for call in test_result['unexpected_tool_calls']:          #unexpected_tool, wrong_order_id, wrong_address, invalid json
        if call['error'] not in failure_types:
            failure_types.append(call['error'])



    #check if the final response is incorrect
    judge_result=test_result['judge_result']

    if judge_result['passed']==False:
        failure_types.append('incorrect_final_response')

    return failure_types