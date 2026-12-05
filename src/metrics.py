def compute_revenue(dataframe):             # Total intäkt för alla ordrar
    revenue_column = dataframe["revenue"]           # ta ut kolumnen "revenue" (intäkten för varje order)
    total = revenue_column.sum()                    # summera alla värden i kolumnen
    total = float(total)                            # gör om till ett vanligt Python-tal
    total = round(total, 2)                         # avrunda till 2 decimaler (kronor och ören)
    return total                                    # skicka tillbaka resultatet

def total_units(dataframe):                 # Totalt antal sålda enheter
    units_column = dataframe["units"]               # ta ut kolumnen "units" (antal enheter per order)
    total = units_column.sum()                      # summera alla värden i kolumnen
    total = int(total)                              # gör om till ett vanligt heltal i Python
    return total                                    # skicka tillbaka resultatet

def average_order_value(dataframe):         # AOV: genomsnittligt ordervärde
    revenue_column = dataframe["revenue"]           # ta ut kolumnen "revenue" (intäkten för varje order)
    total = revenue_column.sum()                    # summera all intäkt
    order_column = dataframe["order_id"]            # ta ut kolumnen "order_id" (ordernummer)
    orders = order_column.nunique()                 # räkna antal unika ordrar
    aov = total / orders                            # dela intäkten på antal ordrar
    aov = float(aov)                                # gör om till ett vanligt Python-tal
    aov = round(aov, 2)                             # avrunda till 2 decimaler
    return aov                                      # skicka tillbaka resultatet

def revenue_per_category(dataframe):        # Intäkt per kategori
    groups = dataframe.groupby("category")          # dela upp raderna i grupper, en per kategori
    revenue = groups["revenue"].sum()               # summera intäkten i varje grupp
    revenue = revenue.sort_values(ascending=False)  # sortera, störst först
    revenue = revenue.round(2)                      # avrunda till 2 decimaler
    return revenue                                  # skicka tillbaka resultatet


def revenue_per_city(dataframe):            # Intäkt per stad
    groups = dataframe.groupby("city")              # dela upp raderna i grupper, en per stad
    revenue = groups["revenue"].sum()               # summera intäkten i varje grupp
    revenue = revenue.sort_values(ascending=False)  # sortera, störst först
    revenue = revenue.round(2)                      # avrunda till 2 decimaler
    return revenue                                  # skicka tillbaka resultatet


def top_categories(dataframe, n=3):          # De n kategorierna med störst intäkt
    groups = dataframe.groupby("category")          # dela upp raderna i en grupp per kategori
    revenue_column = groups["revenue"]              # ta ut kolumnen "revenue" i varje grupp
    total = revenue_column.sum()                    # summera intäkten i varje grupp
    total = total.sort_values(ascending=False)      # sortera, störst först
    total = total.round(2)                          # avrunda till 2 decimaler
    top = total.head(n)                             # ta de n första (standard: 3)
    return top                                      # skicka tillbaka resultatet
