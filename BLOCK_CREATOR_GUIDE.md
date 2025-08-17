# 🧩 Block-based Command Creator - User Guide

## 📖 Overview

The Block-based Command Creator is a visual, drag-and-drop interface that allows users to create Telegram bot commands without any coding knowledge. Users can combine different types of blocks to build complex workflows that are automatically converted to Python code.

## 🚀 Getting Started

### Accessing the Block Creator

1. **Navigate to Block Creator**: Click on "Block Creator" in the main navigation menu
2. **Create New Command**: Click "Create New Command" button
3. **Select Bot Account**: Choose which Telegram account will use this command

### Interface Overview

The Block Creator interface consists of three main panels:

- **Left Panel (Block Palette)**: Contains all available blocks organized by category
- **Center Panel (Workspace)**: Where you drag and drop blocks to create your workflow
- **Right Panel (Properties)**: Configure block parameters and command settings

## 🧱 Understanding Blocks

### Block Categories

#### 1. **Actions** (Green)
- **Send Message**: Send text messages to the chat
- **Delay**: Wait for a specified time before continuing
- **API Call**: Make HTTP requests to external services

#### 2. **Logic** (Yellow)
- **If Condition**: Execute code only if a condition is true
- **Loop**: Repeat actions multiple times
- **Comparison**: Compare values and make decisions

#### 3. **Variables** (Blue)
- **Variable**: Create and store data
- **String Operations**: Manipulate text (uppercase, lowercase, etc.)
- **Data Processing**: Transform and format data

#### 4. **Math** (Red)
- **Math Operations**: Perform calculations (add, subtract, multiply, divide)
- **Random Number**: Generate random numbers within a range
- **Number Processing**: Round, format, and manipulate numbers

### Block Structure

Each block has:
- **Input Ports** (left side): Receive data from other blocks
- **Output Ports** (right side): Send data to other blocks
- **Parameters**: Configurable settings for the block's behavior

## 🎯 Creating Your First Command

### Step 1: Basic Greeting Command

1. **Drag a "Send Message" block** from the Actions category to the workspace
2. **Configure the block**:
   - Click on the block to select it
   - In the Properties panel, set the message to "Hello! Welcome to our bot!"
3. **Set command details**:
   - Command Name: "Greeting"
   - Trigger Word: "!hello"
   - Select your bot account
4. **Save the command**

### Step 2: Random Number Generator

1. **Drag a "Random Number" block** from the Math category
2. **Configure it**:
   - Minimum: 1
   - Maximum: 100
   - Result Variable: "random_num"
3. **Drag a "Send Message" block** and connect it to the Random Number block
4. **Set the message** to "Your random number is: {random_num}"
5. **Save the command**

### Step 3: Conditional Response

1. **Drag a "Variable" block** and set:
   - Variable Name: "hour"
   - Value: "12"
2. **Drag an "If Condition" block** and connect it
3. **Set the condition** to "hour < 12"
4. **Drag two "Send Message" blocks** and connect them to the If block
5. **Set messages**:
   - First: "Good morning!"
   - Second: "Good afternoon!"
6. **Save the command**

## 🔗 Connecting Blocks

### How to Connect Blocks

1. **Click and drag** from an output port (right side) of one block
2. **Drag to** an input port (left side) of another block
3. **Release** to create the connection

### Connection Types

- **Data Flow**: Variables and values pass from one block to another
- **Control Flow**: Execution order is determined by connections
- **Conditional Flow**: If blocks can have multiple output paths

## ⚙️ Block Parameters

### Common Parameter Types

#### Text Input
- **Usage**: Messages, variable names, conditions
- **Example**: "Hello world", "user_name", "count > 5"

#### Number Input
- **Usage**: Delays, counts, mathematical values
- **Example**: 5 (seconds), 100 (maximum), 1.5 (multiplier)

#### Select Dropdown
- **Usage**: Choose from predefined options
- **Example**: Loop type (for/while), operation type (add/subtract)

### Variable References

Use `{variable_name}` in text fields to reference variables:
- Message: "Hello {user_name}!"
- Condition: "{count} > 10"

## 📋 Using Templates

### Available Templates

1. **Simple Greeting** (Beginner)
   - Sends a basic welcome message
   - Good for learning the interface

2. **Random Number Generator** (Beginner)
   - Generates and displays random numbers
   - Demonstrates variable usage

3. **Conditional Response** (Intermediate)
   - Shows different messages based on conditions
   - Teaches logic and branching

### Loading Templates

1. **Click "Use Template"** on any template card
2. **Modify the blocks** as needed
3. **Set your command details** (name, trigger, account)
4. **Save the command**

## 🎨 Advanced Features

### Custom Templates

1. **Create a command** using the block system
2. **Check "Save as template"** when saving
3. **Your command becomes available** as a template for reuse

### Complex Workflows

#### Multi-Step Process
1. **Get user input** (Variable block)
2. **Process the data** (Math/String operations)
3. **Make decisions** (If conditions)
4. **Send responses** (Send Message blocks)

#### Looping
1. **Set up a loop** (Loop block)
2. **Add actions inside** the loop
3. **Use variables** to track progress

## 🔧 Troubleshooting

### Common Issues

#### Block Won't Connect
- **Check port types**: Make sure you're connecting compatible ports
- **Verify block order**: Some blocks need to be connected in sequence
- **Clear workspace**: Try removing and re-adding blocks

#### Command Not Working
- **Check trigger word**: Make sure it starts with "!" and is unique
- **Verify bot account**: Ensure the selected account is active
- **Test syntax**: Use simple blocks first, then add complexity

#### Generated Code Errors
- **Review parameters**: Check that all required fields are filled
- **Simplify workflow**: Break complex commands into smaller parts
- **Use templates**: Start with working examples and modify them

### Best Practices

1. **Start Simple**: Begin with basic commands and gradually add complexity
2. **Test Frequently**: Save and test your commands as you build them
3. **Use Variables**: Store and reuse values to make commands more flexible
4. **Document Your Work**: Add descriptions to your commands
5. **Use Templates**: Leverage existing templates to learn and save time

## 📚 Examples

### Example 1: Weather Bot
```
Variable: city = "London"
API Call: weather.com/api/{city}
If Condition: temperature > 20
Send Message: "It's warm in {city}!"
Send Message: "It's cold in {city}!"
```

### Example 2: Calculator
```
Variable: num1 = 10
Variable: num2 = 5
Math Operation: result = num1 + num2
Send Message: "{num1} + {num2} = {result}"
```

### Example 3: Welcome Bot
```
Variable: user_name = "John"
If Condition: hour < 12
Send Message: "Good morning, {user_name}!"
Send Message: "Good afternoon, {user_name}!"
```

## 🎓 Learning Path

### Beginner Level
1. **Start with templates** to understand the interface
2. **Create simple greeting commands**
3. **Learn to use variables** and basic operations
4. **Practice connecting blocks** in different ways

### Intermediate Level
1. **Use conditional logic** with If blocks
2. **Create loops** for repetitive actions
3. **Combine multiple block types** in one command
4. **Use string operations** to format messages

### Advanced Level
1. **Create complex workflows** with multiple conditions
2. **Use API calls** to integrate external services
3. **Build interactive commands** that respond to user input
4. **Create reusable templates** for your team

## 🆘 Support

### Getting Help
- **Help Modal**: Click the help button (?) in the Block Creator
- **Documentation**: Refer to this guide for detailed instructions
- **Templates**: Use existing templates as examples
- **Community**: Ask questions in the support forum

### Tips for Success
- **Experiment freely**: The Block Creator is designed to be forgiving
- **Save often**: Don't lose your work
- **Start small**: Build complex commands step by step
- **Learn from examples**: Study how templates work

---

## 🎉 Congratulations!

You've mastered the Block-based Command Creator! You can now create powerful Telegram bot commands without writing a single line of code. The visual interface makes it easy to build complex workflows that would normally require extensive programming knowledge.

**Happy creating!** 🚀


