from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px
import statsmodels

app = Flask(__name__)

# Load the dataset
data = pd.read_csv('all_cities_data.csv')

@app.route('/')
def home():
    locations = data['location'].unique().tolist()
    locations.sort()
    industries = data['industry'].unique().tolist()
    industries.sort()
    ratings = [1, 2, 3, 4, 5]
    types = data['type'].unique().tolist()
    types.sort()
    return render_template('home.html', loc=locations, ind=industries, rat=ratings, type=types)

@app.route('/submit/', methods=['POST'])
def submit():
    if request.method == 'POST':
        location = request.form.get('location')
        industry = request.form.get('industry')
        rating = float(request.form.get('rating'))
        job_type = request.form.get('type')
        action = request.form.get('action')  # New radio input

        filtered = data[(data['location'] == location) &
                        (data['industry'] == industry) &
                        (data['company_rating'] >= rating) &
                        (data['type'] == job_type)].reset_index(drop=True)

        if action == 'table':
            return render_template('table.html', filtered_data=filtered)

        # Else, show visualizations
        fig1 = px.scatter(filtered, x="company_rating", y="company_name", title="Rating vs Company Name", height=400, width=500)
        fig1.update_traces(marker=dict(size=8, color='blue', line=dict(width=1, color='black')))
        fig2 = px.histogram(filtered, x='company_rating', nbins=15, title='Distribution of Company Ratings', height=400, width=500)
        fig2.update_traces(marker_line_width=1.5, marker_line_color="black")  # Adjust border width and color
        # fig3 = px.box(filtered, x="type", y="company_rating", title="Type vs Rating Distribution", height=400, width=500)
        # fig3.update_traces(marker=dict(size=8, color='blue', line=dict(width=1, color='black')))

        # fig4 = px.histogram(filtered, x="years_old",nbins=20, title="Distribution of Years Old", height=400, width=500)
        # fig4.update_traces(marker_line_width=1.5, marker_line_color="black")
        fig5 = px.histogram(filtered, x='years_old', nbins=20, title='Distribution of Company Age', height=400, width=500)
        fig5.update_traces(marker_line_width=1.5, marker_line_color="black")
        fig6 = px.pie(filtered, names='company_name', values='company_rating', title='Company Ratings Distribution', height=400, width=500)
        fig6.update_traces(marker=dict(line=dict(color='black', width=2)))

        fig7 = px.bar(filtered, x='size', y='company_rating', title='Company Rating by Size',height=400,width=500)
        fig7.update_traces(marker_line_width=1.5, marker_line_color="black")
        fig8 = px.scatter(filtered, x='years_old', y='company_rating',
                 title='Company Age vs. Company Rating',
                 height=400, width=500)
        fig8.update_traces(marker=dict(size=8, color='blue', line=dict(width=1, color='black')))


        return render_template('visualization.html',
                               fig1=fig1.to_html(full_html=False),
                               fig2=fig2.to_html(full_html=False),
                            #    fig3=fig3.to_html(full_html=False),
                            #    fig4=fig4.to_html(full_html=False),
                               fig5=fig5.to_html(full_html=False),
                               fig6=fig6.to_html(full_html=False),
                               fig7=fig7.to_html(full_html=False),
                               fig8=fig8.to_html(full_html=False),


                               filtered_data=filtered)

if __name__ == '__main__':
    app.run(debug=True, port=5004, host='localhost')
