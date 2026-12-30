import json
from statsmodels.stats.contingency_tables import mcnemar
from phrasing_variants import phrasing_variants
from itertools import product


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


#H0: Both models have the same probability of success
#H1: The models have different probabilities of success

#significance level
alpha=0.05


#pair results from both models
paired_results={}

for result in results:
    key=(result['scenario'],result['repetition'])

    if key not in paired_results:
        paired_results[key]={}

    paired_results[key][result['model']]=result['passed']

print('Number of pairs:',len(paired_results))

#check for incomplete pairs
incomplete_pairs=[]

for key in paired_results:
    if 'Gemma' not in paired_results[key] or 'Mistral' not in paired_results[key]:
        incomplete_pairs.append(key)

print('Incomplete pairs:',len(incomplete_pairs))


#count paired outcomes
both_passed=0
only_gemma_passed=0
only_mistral_passed=0
both_failed=0

for key in paired_results:
    gemma_passed=paired_results[key]['Gemma']
    mistral_passed=paired_results[key]['Mistral']

    if gemma_passed==True and mistral_passed==True:
        both_passed+=1

    elif gemma_passed==True and mistral_passed==False:
        only_gemma_passed+=1

    elif gemma_passed==False and mistral_passed==True:
        only_mistral_passed+=1

    elif gemma_passed==False and mistral_passed==False:
        both_failed+=1

print('Both passed:',both_passed)
print('Only Gemma passed:',only_gemma_passed)
print('Only Mistral passed:',only_mistral_passed)
print('Both failed:',both_failed)

#create contingency table
contingency_table=[
    [both_passed,only_gemma_passed],
    [only_mistral_passed,both_failed]
]

print('Contingency table:',contingency_table)


#perform McNemar's test
test_result=mcnemar(contingency_table,exact=True)

print('P-value:',test_result.pvalue)

#check statistical significance
if test_result.pvalue<=alpha:
    print('Reject H0: statistically significant difference')
else:
    print('Fail to reject H0: no statistically significant difference')






#map scenario variants to base scenarios
base_scenario_mapping={}

for scenario_name in phrasing_variants:
    for style in phrasing_variants[scenario_name]:
        variant_name=scenario_name+'_'+style
        base_scenario_mapping[variant_name]=scenario_name

print('Number of mapped variants:',len(base_scenario_mapping))


#count successful runs per base scenario
base_scenario_success={}

for result in results:
    base_scenario=base_scenario_mapping[result['scenario']]
    model_name=result['model']

    if base_scenario not in base_scenario_success:
        base_scenario_success[base_scenario]={'Gemma':0,'Mistral':0}

    if result['passed']==True:
        base_scenario_success[base_scenario][model_name]+=1

for base_scenario in base_scenario_success:
    print(base_scenario,base_scenario_success[base_scenario])



#calculate differences per base scenario
base_scenario_differences={}

for base_scenario in base_scenario_success:
    gemma_success=base_scenario_success[base_scenario]['Gemma']
    mistral_success=base_scenario_success[base_scenario]['Mistral']

    difference=gemma_success-mistral_success
    base_scenario_differences[base_scenario]=difference

print(base_scenario_differences)
print('Total difference:',sum(base_scenario_differences.values()))


#prepare differences for permutation test
differences=[]

for base_scenario in base_scenario_differences:
    if base_scenario_differences[base_scenario]!=0:
        differences.append(base_scenario_differences[base_scenario])

print('Non-zero differences:',differences)
print('Number of non-zero differences:',len(differences))


#create all possible sign combinations
sign_combinations=list(product([1,-1],repeat=len(differences)))

print('Number of combinations:',len(sign_combinations))


#calculate the total difference for each combination
permuted_differences=[]

for combination in sign_combinations:
    total=0

    for i in range(len(differences)):
        total+=differences[i]*combination[i]

    permuted_differences.append(total)

print('Number of permuted differences:',len(permuted_differences))

print('Maximum difference:',max(permuted_differences))
print('Minimum difference:',min(permuted_differences))

#count extreme differences
observed_difference=sum(differences)
extreme_count=0

for difference in permuted_differences:
    #count differences at least as large as the observed difference to check how unusual our real result is under H0
    if abs(difference)>=abs(observed_difference):
        extreme_count+=1

print('Observed difference:',observed_difference)
print('Extreme differences:',extreme_count)

#calculate the permutation test p-value
permutation_pvalue=extreme_count/len(permuted_differences)

print('Permutation p-value:',permutation_pvalue)






#sensitivity analysis with 19 scenario groups
grouped_differences={}

for base_scenario in base_scenario_differences:
    group_name=base_scenario

    if base_scenario.startswith('context_distance'):
        group_name=base_scenario.replace('_d6','').replace('_d9','')

    if group_name not in grouped_differences:
        grouped_differences[group_name]=0

    grouped_differences[group_name]+=base_scenario_differences[base_scenario]

print(grouped_differences)
print('Number of groups:',len(grouped_differences))
print('Total grouped difference:',sum(grouped_differences.values()))

#prepare non-zero differences for 19 groups
grouped_nonzero_differences=[]

for group_name in grouped_differences:
    if grouped_differences[group_name]!=0:
        grouped_nonzero_differences.append(grouped_differences[group_name])

print('Grouped non-zero differences:',grouped_nonzero_differences)
print('Number of grouped non-zero differences:',len(grouped_nonzero_differences))

#create all possible sign combinations for 19 groups
grouped_sign_combinations=list(product([1,-1],repeat=len(grouped_nonzero_differences)))

print('Number of grouped combinations:',len(grouped_sign_combinations))

#calculate the total difference for each combination
grouped_permuted_differences=[]

for combination in grouped_sign_combinations:
    total=0

    for i in range(len(grouped_nonzero_differences)):
        total+=grouped_nonzero_differences[i]*combination[i]

    grouped_permuted_differences.append(total)

print('Number of grouped permuted differences:',len(grouped_permuted_differences))

#count differences at least as large as the observed difference
#to check how unusual our real result is under H0
grouped_observed_difference=sum(grouped_nonzero_differences)
grouped_extreme_count=0

for difference in grouped_permuted_differences:
    if abs(difference)>=abs(grouped_observed_difference):
        grouped_extreme_count+=1

print('Grouped observed difference:',grouped_observed_difference)
print('Grouped extreme differences:',grouped_extreme_count)

#calculate the permutation test p-value
grouped_permutation_pvalue=grouped_extreme_count/len(grouped_permuted_differences)

print('Grouped permutation p-value:',grouped_permutation_pvalue)

#check statistical significance
if grouped_permutation_pvalue<=alpha:
    print('Reject H0: statistically significant difference')
else:
    print('Fail to reject H0: no statistically significant difference')