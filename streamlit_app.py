import streamlit as st
import pandas as pd
from mongo import connect_mongo, video_query
import pandas as pd
import requests

def main():
    st.title("Freshwater Aqarium Fish Tracking")

    st.subheader("Original Video")
    st.video("output_video2.mp4")

    st.subheader("Fish Tracking Results")
    st.video("output_video2_tracked.mp4")

    client = connect_mongo()
    db = client["fishes"]

    results = video_query(db, "output_video2")
    df = pd.DataFrame(results)
    df.drop(columns=["video_name"], inplace=True)

    st.subheader("Dataframe of above Video Results:")
    st.dataframe(df)

    code = """
    import requests
    import pandas as pd


    #Starter code to test the API
    def main():
        try:
            day = "05/02/2025"
            hour = "12 PM"

            #Split string to pass to the API URI
            day = day.split("/")[1]
            hour = hour.split(" ")[0]

            url = f"http://34.171.12.183:8080/live_fish/?day={day}&hour_24={hour}"
            response = requests.get(url)
            data = response.json()
            df = pd.DataFrame(data)

            print(df.head())
        except requests.exceptions.RequestException as e:
            print(f"API is probably offline. Exception:  {e}")

    main()
    """

    st.code(code, language="python")

def selectboxes_query():
    st.title("Fish Tracking Data Request")

    select_day = st.selectbox(
        'Select a Day to retrieve data from.',
        ('05/02/2025', '05/03/2025'),
        index=None,
        placeholder="Select a day"
    )

    select_hour = st.selectbox(
        'Select an Hour to retrieve data from.',
        ('8 AM', '9 AM', '12 PM', '1 PM'),
        index=None,
        placeholder="Select an hour"
    )

    if select_hour == "1 PM":
        select_hour = "13 PM"

    return select_day, select_hour

def data_request(day, hour):
    try:
        url = f"http://34.171.12.183:8080/live_fish/?day={day}&hour_24={hour}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            #Put data in dataframe
            return pd.DataFrame(data)
        else:
            st.write("Error: Unable to retreive data from the API.")
            print("Failed to retrieve data from the API. Status code:", response.status_code)
    except requests.exceptions.RequestException as e:
        st.write("Error: Unable to retreive data from the API. (API is probably offline, tell Steven to turn it on.)")

if __name__ == "__main__":
    main()

    select_day, select_hour = selectboxes_query()
    #print(select_day, select_hour)

    if select_day and select_hour:
        #Store text values to display in the dataframe header
        select_day_text = select_day
        select_hour_text = select_hour

        #Split string to pass to the API
        select_day = select_day.split("/")[1]
        select_hour = select_hour.split(" ")[0]

        if int(select_hour) == 13:
            select_hour_text = "1 PM"

        df = data_request(select_day, select_hour)
        if df is not None:
            if df.empty:
                st.write(f"No data found for {select_day_text} - {select_hour_text}")
            else:
                st.subheader("Fish Detections from " + select_day_text + " - " + select_hour_text)
                st.dataframe(df)
