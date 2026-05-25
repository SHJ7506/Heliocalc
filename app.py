from flask import Flask, render_template, request, redirect, url_for
import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend
import matplotlib.pyplot as plt
import numpy as np
import os

app = Flask(__name__)

# Ensure static folder exists for saving graphs
GRAPH_FOLDER = os.path.join(app.static_folder, 'graphs')
os.makedirs(GRAPH_FOLDER, exist_ok=True)

# Solar panel efficiency - assumes 70% reduction in grid consumption
SOLAR_EFFICIENCY = 0.70


@app.route('/')
def index():
    """Render the data input form."""
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate_graph():
    """Process form data and generate comparison graphs."""
    try:
        # Get month names, power values, and bill amounts from form
        months = []
        power_values = []
        bill_values = []
        
        for i in range(1, 6):
            month_name = request.form.get(f'month{i}')
            power_value = request.form.get(f'value{i}')
            bill_value = request.form.get(f'bill{i}')
            
            if month_name and power_value and bill_value:
                months.append(month_name)
                power_values.append(float(power_value))
                bill_values.append(float(bill_value))
        
        if len(months) != 5:
            return redirect(url_for('index'))
        
        # Calculate solar panel projections (70% reduction)
        solar_power = [p * (1 - SOLAR_EFFICIENCY) for p in power_values]
        solar_bills = [b * (1 - SOLAR_EFFICIENCY) for b in bill_values]
        
        # ============================================
        # GRAPH 1: Current Power Consumption & Bills
        # ============================================
        fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        fig1.suptitle('📊 Your Current Electricity Usage', fontsize=18, fontweight='bold', color='#333')
        
        # Power consumption chart
        x = np.arange(len(months))
        bars1 = ax1.bar(x, power_values, color='#FF6B6B', edgecolor='#C0392B', linewidth=2)
        ax1.set_xlabel('Months', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Power Consumption (kWh)', fontsize=12, fontweight='bold')
        ax1.set_title('Power Consumption', fontsize=14, fontweight='bold', color='#E74C3C')
        ax1.set_xticks(x)
        ax1.set_xticklabels(months, rotation=45, ha='right')
        ax1.set_facecolor('#FFF5F5')
        
        # Add value labels
        for bar, val in zip(bars1, power_values):
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                    f'{val:.1f}', ha='center', va='bottom', fontweight='bold', fontsize=10)
        
        # Bill chart
        bars2 = ax2.bar(x, bill_values, color='#E74C3C', edgecolor='#922B21', linewidth=2)
        ax2.set_xlabel('Months', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Bill Amount (₹)', fontsize=12, fontweight='bold')
        ax2.set_title('Electricity Bills', fontsize=14, fontweight='bold', color='#C0392B')
        ax2.set_xticks(x)
        ax2.set_xticklabels(months, rotation=45, ha='right')
        ax2.set_facecolor('#FFF5F5')
        
        for bar, val in zip(bars2, bill_values):
            ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                    f'₹{val:.0f}', ha='center', va='bottom', fontweight='bold', fontsize=10)
        
        fig1.set_facecolor('#FFFEF0')
        plt.tight_layout()
        plt.savefig(os.path.join(GRAPH_FOLDER, 'current_usage.png'), dpi=100, bbox_inches='tight', facecolor='#FFFEF0')
        plt.close(fig1)
        
        # ============================================
        # GRAPH 2: With Solar Panel - Projected Savings
        # ============================================
        fig2, (ax3, ax4) = plt.subplots(1, 2, figsize=(14, 6))
        fig2.suptitle('☀️ With Solar Panel Installation (70% Savings)', fontsize=18, fontweight='bold', color='#333')
        
        # Comparison Power chart
        width = 0.35
        bars3a = ax3.bar(x - width/2, power_values, width, label='Without Solar', color='#FF6B6B', edgecolor='#C0392B')
        bars3b = ax3.bar(x + width/2, solar_power, width, label='With Solar', color='#2ECC71', edgecolor='#1E8449')
        ax3.set_xlabel('Months', fontsize=12, fontweight='bold')
        ax3.set_ylabel('Grid Power (kWh)', fontsize=12, fontweight='bold')
        ax3.set_title('Power from Grid', fontsize=14, fontweight='bold', color='#27AE60')
        ax3.set_xticks(x)
        ax3.set_xticklabels(months, rotation=45, ha='right')
        ax3.legend()
        ax3.set_facecolor('#F0FFF0')
        
        for bar, val in zip(bars3b, solar_power):
            ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                    f'{val:.1f}', ha='center', va='bottom', fontweight='bold', fontsize=9, color='#1E8449')
        
        # Comparison Bill chart
        bars4a = ax4.bar(x - width/2, bill_values, width, label='Without Solar', color='#E74C3C', edgecolor='#922B21')
        bars4b = ax4.bar(x + width/2, solar_bills, width, label='With Solar', color='#27AE60', edgecolor='#1E8449')
        ax4.set_xlabel('Months', fontsize=12, fontweight='bold')
        ax4.set_ylabel('Bill Amount (₹)', fontsize=12, fontweight='bold')
        ax4.set_title('Electricity Bills', fontsize=14, fontweight='bold', color='#27AE60')
        ax4.set_xticks(x)
        ax4.set_xticklabels(months, rotation=45, ha='right')
        ax4.legend()
        ax4.set_facecolor('#F0FFF0')
        
        for bar, val in zip(bars4b, solar_bills):
            ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                    f'₹{val:.0f}', ha='center', va='bottom', fontweight='bold', fontsize=9, color='#1E8449')
        
        fig2.set_facecolor('#FFFEF0')
        plt.tight_layout()
        plt.savefig(os.path.join(GRAPH_FOLDER, 'solar_savings.png'), dpi=100, bbox_inches='tight', facecolor='#FFFEF0')
        plt.close(fig2)
        
        # ============================================
        # Calculate Statistics
        # ============================================
        total_power = sum(power_values)
        total_bill = sum(bill_values)
        total_solar_power = sum(solar_power)
        total_solar_bill = sum(solar_bills)
        
        power_savings = total_power - total_solar_power
        bill_savings = total_bill - total_solar_bill
        
        stats = {
            # Current usage stats
            'total_power': round(total_power, 2),
            'total_bill': round(total_bill, 2),
            'avg_power': round(total_power / 5, 2),
            'avg_bill': round(total_bill / 5, 2),
            'max_power': round(max(power_values), 2),
            'max_power_month': months[power_values.index(max(power_values))],
            'max_bill': round(max(bill_values), 2),
            'max_bill_month': months[bill_values.index(max(bill_values))],
            
            # Solar panel projections
            'solar_total_power': round(total_solar_power, 2),
            'solar_total_bill': round(total_solar_bill, 2),
            'power_savings': round(power_savings, 2),
            'bill_savings': round(bill_savings, 2),
            'savings_percent': 70
        }
        
        return render_template('result.html', stats=stats)
        
    except Exception as e:
        print(f"Error: {e}")
        return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)