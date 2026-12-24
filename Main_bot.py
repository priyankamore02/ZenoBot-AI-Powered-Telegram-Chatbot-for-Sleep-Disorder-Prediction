import os
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.impute import SimpleImputer
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
from telegram.error import BadRequest

# Dictionary to store user data
user_data = {}

# Load and preprocess the CSV data
data = pd.read_csv('backenddata.csv')
data = data.drop('Person ID', axis=1)  # Drop 'Person ID' if not useful for prediction

# Handle categorical data (e.g., Gender, BMI Category, and Sleep Disorder)
le = LabelEncoder()
# Encode categorical columns
for column in ['Gender', 'Sleep Disorder']:
    data[column] = le.fit_transform(data[column])

# Encode BMI Category using a separate LabelEncoder (since it's categorical)
le_BMI = LabelEncoder()
data['BMI Category'] = le_BMI.fit_transform(data['BMI Category'])

# Split 'Blood Pressure' into 'Systolic' and 'Diastolic'
data[['Systolic BP', 'Diastolic BP']] = data['Blood Pressure'].str.split('/', expand=True)
data[['Systolic BP', 'Diastolic BP']] = data[['Systolic BP', 'Diastolic BP']].apply(pd.to_numeric)
data = data.drop('Blood Pressure', axis=1)

# Define features and target variable
features = ['Age', 'Sleep Duration', 'Quality of Sleep', 'BMI Category', 'Systolic BP', 'Diastolic BP', 'Heart Rate', 'Daily Steps']
X = data[features]
y = data['Sleep Disorder']

# Handle missing values:
# For numeric columns, use SimpleImputer with 'mean' strategy
numeric_features = ['Age', 'Sleep Duration', 'Quality of Sleep', 'Systolic BP', 'Diastolic BP', 'Heart Rate', 'Daily Steps']
imputer_numeric = SimpleImputer(strategy='mean')
X[numeric_features] = imputer_numeric.fit_transform(X[numeric_features])

# For categorical columns, use SimpleImputer with 'most_frequent' strategy
categorical_features = ['BMI Category']
imputer_categorical = SimpleImputer(strategy='most_frequent')
X[categorical_features] = imputer_categorical.fit_transform(X[categorical_features])

# Create a decision tree classifier
model = DecisionTreeClassifier()

# Train the model
model.fit(X, y)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Start command handler."""
    await update.message.reply_text(
        "Welcome to the Sleep Disorder Prediction Bot! I'll ask you for some health metrics. Type /begin to start."
    )

async def begin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Initiates the data collection."""
    user_data[update.effective_user.id] = {}
    await ask_question(update, "What is your age?", "age")

async def ask_question(update: Update, question: str, key: str) -> None:
    """Helper function to ask a question and store the key for the user's input."""
    user_data[update.effective_user.id]["next_key"] = key
    await update.message.reply_text(question)

async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the user's input for questions."""
    user_id = update.effective_user.id
    if user_id not in user_data or "next_key" not in user_data[user_id]:
        await update.message.reply_text("Please start by typing /begin.")
        return

    # Save the user's input
    key = user_data[user_id].pop("next_key")
    user_data[user_id][key] = update.message.text

    # Validation logic for each question and progression
    if key == "age":
        if not user_data[user_id][key].isdigit() or not (0 < int(user_data[user_id][key]) <= 100):
            await ask_question(update, "Invalid input. Please enter a valid age (1-100).", "age")
            return
        await ask_question(update, "How many hours do you sleep per day? (e.g., 7.5)", "sleep_time")

    elif key == "sleep_time":
        try:
            sleep_time = float(user_data[user_id][key])
            if not (0 < sleep_time <= 24):
                await ask_question(update, "Invalid input. Please enter a valid number for sleep hours.", "sleep_time")
                return
        except ValueError:
            await ask_question(update, "Invalid input. Please enter a valid number for sleep hours.", "sleep_time")
            return
        await ask_question(update, "On a scale of 1-10, how would you rate your sleep quality?", "sleep_level")

    elif key == "sleep_level":
        try:
            sleep_level = int(user_data[user_id][key])
            if sleep_level < 1 or sleep_level > 10:
                await ask_question(update, "Please rate your sleep quality on a scale of 1-10.", "sleep_level")
                return
        except ValueError:
            await ask_question(update, "Please rate your sleep quality on a scale of 1-10.", "sleep_level")
            return
        await ask_question(update, "How many steps do you take daily?", "daily_steps")

    elif key == "daily_steps":
        try:
            daily_steps = int(user_data[user_id][key])
            if daily_steps <= 0:
                await ask_question(update, "Please enter a valid number for daily steps.", "daily_steps")
                return
        except ValueError:
            await ask_question(update, "Please enter a valid number for daily steps.", "daily_steps")
            return
        await ask_question(update, "What is your heart rate?", "heart_rate")

    elif key == "heart_rate":
        try:
            heart_rate = int(user_data[user_id][key])
            if heart_rate <= 0:
                await ask_question(update, "Please enter a valid heart rate.", "heart_rate")
                return
        except ValueError:
            await ask_question(update, "Please enter a valid heart rate.", "heart_rate")
            return
        await ask_question(update, "What is your systolic blood pressure?", "sys_bp")

    elif key == "sys_bp":
        try:
            sys_bp = int(user_data[user_id][key])
            if sys_bp <= 0:
                await ask_question(update, "Please enter a valid systolic blood pressure.", "sys_bp")
                return
        except ValueError:
            await ask_question(update, "Please enter a valid systolic blood pressure.", "sys_bp")
            return
        await ask_question(update, "What is your diastolic blood pressure?", "dia_bp")

    elif key == "dia_bp":
        try:
            dia_bp = int(user_data[user_id][key])
            if dia_bp <= 0:
                await ask_question(update, "Please enter a valid diastolic blood pressure.", "dia_bp")
                return
        except ValueError:
            await ask_question(update, "Please enter a valid diastolic blood pressure.", "dia_bp")
            return
        await ask_bmi_question(update)

async def ask_bmi_question(update: Update) -> None:
    """Ask user to select a BMI category."""
    keyboard = [
        [InlineKeyboardButton("Underweight", callback_data="bmi_Underweight")],
        [InlineKeyboardButton("Normal", callback_data="bmi_Normal")],
        [InlineKeyboardButton("Overweight", callback_data="bmi_Overweight")],
        [InlineKeyboardButton("Obese", callback_data="bmi_Obese")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Please select your BMI category:", reply_markup=reply_markup)

async def bmi_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the user's BMI category selection."""
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    bmi_value = query.data.split("_")[1]  # Extract value like 'Normal', 'Obese'
    if bmi_value not in le_BMI.classes_:
        user_data.pop(user_id, None)
        await query.edit_message_text(
            "The current model does not support this BMI category. "
            "No prediction can be made. Type /begin to start again."
        )
        return
    if user_id in user_data:
        user_data[user_id]['bmi_category'] = bmi_value
        # Add Predict button
        keyboard = [[InlineKeyboardButton("Predict", callback_data="predict")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("BMI Category set. Click Predict to get your result.", reply_markup=reply_markup)

async def predict(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the prediction and provides recommendations."""
    query = update.callback_query
    try:
        await query.answer()  # This could raise BadRequest if the query is too old
    except BadRequest as e:
        print(f"Error: {e}")
        await query.edit_message_text("Sorry, your session expired. Please try again.")
        return

    user_id = query.from_user.id

    if user_id in user_data:
        # Collect data and run prediction
        user_input = user_data[user_id]

        required_keys = {
            "age", "sleep_time", "sleep_level", "daily_steps",
            "heart_rate", "sys_bp", "dia_bp", "bmi_category"
        }

        if not required_keys.issubset(user_input) or "next_key" in user_input:
            user_data.pop(user_id, None)
            await query.edit_message_text(
                "Your assessment is incomplete. Please type /begin to start again."
            )
            return

        # Make sure the input data is properly formatted and matches the model
        new_person_data = {
            'Age': int(user_input['age']),
            'Sleep Duration': float(user_input['sleep_time']),
            'Quality of Sleep': int(user_input['sleep_level']),
            'BMI Category': le_BMI.transform([user_input['bmi_category']])[0],  # Use le_BMI for BMI Category
            'Systolic BP': float(user_input['sys_bp']),
            'Diastolic BP': float(user_input['dia_bp']),
            'Heart Rate': int(user_input['heart_rate']),
            'Daily Steps': int(user_input['daily_steps']),
        }

        new_person_input = pd.DataFrame([new_person_data], columns=features)
        prediction = model.predict(new_person_input)

        # Check if the prediction is valid
        if prediction is None or len(prediction) == 0:
            await query.edit_message_text("Sorry, there was an issue with making the prediction. Please try again.")
            return

        # Convert numeric prediction back to categorical label
        try:
            sleep_disorder = le.inverse_transform([prediction])[0]
        except ValueError as e:
            print(f"Error during inverse transform: {e}")
            await query.edit_message_text("An error occurred while decoding the prediction. Please try again.")
            return

        well_being_message = generate_recommendation(new_person_data)

        # Display prediction results
        response = "\n".join([f"{key.capitalize()}: {value}" for key, value in user_input.items()])
        await query.edit_message_text(
            f"Your data:\n{response}\n\nSleep Disorder: {sleep_disorder}\n\n{well_being_message}"
        )
        del user_data[user_id]
    else:
        await query.edit_message_text("No data to predict.")

def generate_recommendation(data):
    """Generate a well-being recommendation based on the user's input."""
    sleep_duration = data['Sleep Duration']
    quality_of_sleep = data['Quality of Sleep']
    daily_steps = data['Daily Steps']
    heart_rate = data['Heart Rate']
    systolic_bp = data['Systolic BP']
    diastolic_bp = data['Diastolic BP']

    recommendations = []

    # Sleep duration and quality recommendations
    if sleep_duration < 6:
        recommendations.append("You need more sleep. Aim for at least 7-8 hours of sleep per day.")
    if quality_of_sleep < 7:
        recommendations.append("Improve your sleep quality. Consider a consistent bedtime routine.")
    
    # Daily steps recommendation
    if daily_steps < 8000:
        recommendations.append("Increase your daily steps. Aim for at least 8000-10000 steps daily.")

    # Heart rate recommendation
    if heart_rate < 60 or heart_rate > 100:
        recommendations.append("Maintain a healthy heart rate (60-100 beats per minute).")

    # Blood pressure recommendations
    if systolic_bp < 90 or systolic_bp > 120 or diastolic_bp < 60 or diastolic_bp > 80:
        recommendations.append("Keep your blood pressure within the normal range (90/60 mmHg to 120/80 mmHg).")

    if not recommendations:
        recommendations.append("Your health metrics look fine. Keep maintaining a healthy lifestyle!")

    return "\n".join(recommendations)

def main() -> None:
    """Run the bot."""
    application = ApplicationBuilder().token(os.environ["TELEGRAM_BOT_TOKEN"]).build()

    # Handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("begin", begin))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    application.add_handler(CallbackQueryHandler(predict, pattern="^predict$"))
    application.add_handler(CallbackQueryHandler(bmi_handler, pattern="^bmi_"))

    # Start the bot
    application.run_polling()

if __name__ == "__main__":
    main()
