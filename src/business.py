def get_summary(df):

    summary = {}

    summary["Average PV Current"] = float(round(df["pv_current"].mean(), 2))
    summary["Maximum PV Current"] = float(round(df["pv_current"].max(), 2))

    summary["Average Battery Voltage"] = float(round(df["bat_volt"].mean(), 2))

    summary["Most Common Battery Status"] = df["bat_status"].mode()[0]

    summary["Most Common Load Status"] = df["load_status"].mode()[0]
    

    return summary
def get_battery_health(df):

    summary = get_summary(df)

    return (
        f"Battery is mostly {summary['Most Common Battery Status']}. "
        f"The average battery voltage is {summary['Average Battery Voltage']} V. "
        f"The battery appears to be healthy."
    )


def get_pv_summary(df):

    summary = get_summary(df)

    return (
        f"Average PV Current is {summary['Average PV Current']} A. "
        f"Maximum PV Current is {summary['Maximum PV Current']} A."
    )


def get_load_summary(df):

    summary = get_summary(df)

    return (
        f"The load is mostly {summary['Most Common Load Status']}."
    )


def get_full_summary(df):

    summary = get_summary(df)

    return (
        f"Average PV Current: {summary['Average PV Current']} A\n"
        f"Maximum PV Current: {summary['Maximum PV Current']} A\n"
        f"Average Battery Voltage: {summary['Average Battery Voltage']} V\n"
        f"Battery Status: {summary['Most Common Battery Status']}\n"
        f"Load Status: {summary['Most Common Load Status']}"
    )