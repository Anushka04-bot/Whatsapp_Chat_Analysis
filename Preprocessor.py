import re
import pandas as pd

def preprocess(data):
    pattern = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}[\u202f\s]?[ap]m\s-\s'
    messages = re.split(pattern, data)[1:]
    dates=re.findall(pattern,data)

    df = pd.DataFrame({
    'user_message': messages,
    'message_date': dates
})

    df['message_date'] = pd.to_datetime(
        df['message_date'],
        format='%d/%m/%Y, %I:%M %p - '
    )

    df.rename(columns={'message_date': 'date'}, inplace=True)
    df[['user', 'message']] = df['user_message'].str.extract(r'^([^:]+):\s?(.*)')

    # If no username exists → it's a system message
    df['user'] = df['user'].fillna('group_notification')
    df['message'] = df['message'].fillna(df['user_message'])
    df['date'].dt.year
    df['year']=df['date'].dt.year
    df['month_num']=df['date'].dt.month
    df['month']=df['date'].dt.month_name()
    df['day']=df['date'].dt.day
    df['hour']=df['date'].dt.hour
    df['minute']=df['date'].dt.minute
    df['day_name'] = df['date'].dt.day_name() 

    period =[]
    for hour in df[['day_name','hour']]['hour']:
        if hour ==23 :
            period.append(str(hour) + "-"+str('00'))
        elif hour ==0:
            period.append(str('00') + "-"+ str(hour+1))
        else:
            period.append(str(hour)+"-"+str(hour+1))
    df['period']=period       


    return df