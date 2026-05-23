
def check_eligibility(age):
    if age >= 18:
        return 'Eligible'
    return 'Not Eligible'
def eligibility_list(func,**kwargs):
    eligible_list = {}
    count = 0
    for key,value in kwargs.items():
        count += 1
        for x,y in value.items():
            if x=='name':
                eligible_list.update({'person '+str(count):{x:y}})
            if x == 'age':
                eligible_list['person '+str(count)][x]=y
                eligible_list['person '+str(count)]['Vote']=str(func(y))
    return eligible_list
data={
    '100':{
    'name':'Arun',
    'age':18,
    'gender':'Male',
    'job':'Engineer',
    },
    '101':{
    'name':'Aravind',
    'age':21,
    'gender':'Male',
    'job':'Engineer',
    },
    '102':{
    'name':'Arjun',
    'age':16,
    'gender':'Male',
    'job':'Engineer',
    },
    '103':{
    'name':'Anjali',
    'age':17,
    'gender':'Female',
    'job':'Engineer',
    },
    '104':{
    'name':'Kumar',
    'age':26,
    'gender':'Male',
    'job':'Engineer',
    }
    }
result=eligibility_list(check_eligibility,**data)
for key,value in result.items():
    print(key,'-->')
    for x,y in value.items():
        print(x,':',y)
    print('\n'+'_'*30)