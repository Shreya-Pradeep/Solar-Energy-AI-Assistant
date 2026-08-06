def get_summary(df):

    summary = {}

    summary["Average PV Current"] = float(round(df["pv_current"].mean(), 2))
    summary["Maximum PV Current"] = float(round(df["pv_current"].max(), 2))

    summary["Average Battery Voltage"] = float(round(df["bat_volt"].mean(), 2))

    summary["Most Common Battery Status"] = df["bat_status"].mode()[0]

    summary["Most Common Load Status"] = df["load_status"].mode()[0]

    summary["Peak Solar Hour"] = (
        df.groupby("hour")["pv_current"].mean().idxmax()
    )

    summary["Peak Load Hour"] = (
        df.groupby("hour")["load_current"].mean().idxmax()
    )

    return summary


def get_recommendation(df):

    summary = get_summary(df)

    recommendations = []

    if summary["Average Battery Voltage"] < 12:
        recommendations.append(
            "Battery voltage is low. Consider charging the battery."
        )
    else:
        recommendations.append(
            "Battery voltage is within the normal operating range."
        )

    if summary["Most Common Battery Status"].lower() == "fault":
        recommendations.append(
            "Battery fault detected. Inspection is recommended."
        )
    else:
        recommendations.append(
            "Battery status appears healthy."
        )

    if summary["Average PV Current"] < 0.5:
        recommendations.append(
            "Solar generation is relatively low. Continue monitoring system performance."
        )
    else:
        recommendations.append(
            "Solar generation is operating normally."
        )

    if summary["Most Common Load Status"].lower() == "on":
        recommendations.append(
            "Load demand is active. Monitor power consumption if required."
        )
    else:
        recommendations.append(
            "Load demand is currently low."
        )

    return recommendations


def get_battery_health(df):

    summary = get_summary(df)

    return (
        f"Battery Status\n"
        f"--------------\n"
        f"Battery Health : {summary['Most Common Battery Status']}\n"
        f"Average Battery Voltage : {summary['Average Battery Voltage']} V\n\n"
        f"Observation:\n"
        f"The battery appears to be operating normally."
    )


def get_pv_summary(df):

    summary = get_summary(df)

    return (
        f"Solar Performance\n"
        f"-----------------\n"
        f"Average PV Current : {summary['Average PV Current']} A\n"
        f"Maximum PV Current : {summary['Maximum PV Current']} A\n"
        f"Peak Generation Hour : {summary['Peak Solar Hour']}:00\n\n"
        f"Observation:\n"
        f"Solar generation is highest around {summary['Peak Solar Hour']}:00."
    )


def get_load_summary(df):

    summary = get_summary(df)

    return (
        f"Load Summary\n"
        f"------------\n"
        f"Most Common Load Status : {summary['Most Common Load Status']}\n"
        f"Peak Load Hour : {summary['Peak Load Hour']}:00\n\n"
        f"Observation:\n"
        f"The highest load demand occurs around {summary['Peak Load Hour']}:00."
    )


def get_full_summary(df):

    summary = get_summary(df)

    recommendations = get_recommendation(df)

    return (
        f"Solar Energy System Report\n"
        f"==========================\n\n"
        f"Average PV Current : {summary['Average PV Current']} A\n"
        f"Maximum PV Current : {summary['Maximum PV Current']} A\n"
        f"Average Battery Voltage : {summary['Average Battery Voltage']} V\n"
        f"Battery Status : {summary['Most Common Battery Status']}\n"
        f"Load Status : {summary['Most Common Load Status']}\n"
        f"Peak Solar Generation Hour : {summary['Peak Solar Hour']}:00\n"
        f"Peak Load Hour : {summary['Peak Load Hour']}:00\n\n"
        f"Overall Observation:\n"
        f"The system appears to be operating normally based on the available dataset.\n\n"
        f"Recommendations:\n"
        f"- " + "\n- ".join(recommendations)
    )