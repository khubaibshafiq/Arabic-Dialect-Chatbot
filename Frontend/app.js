const App = () => {
    const [currentDialect, setCurrentDialect] = React.useState('hijazi');
    const [messages, setMessages] = React.useState([
        {
            id: 1,
            type: 'bot',
            text: 'مرحبا بك! Welcome to Arabic Dialect Translator!\n\nType any English phrase and I\'ll translate it to your chosen dialect.\n\nChoose a dialect (Hijazi, Najdi, or Gulf) to get started!'
        }
    ]);
    const [inputValue, setInputValue] = React.useState('');
    const [isLoading, setIsLoading] = React.useState(false);
    const [activeTab, setActiveTab] = React.useState('chat');
    const [history, setHistory] = React.useState([]);
    const [wordOfDay, setWordOfDay] = React.useState(null);
    const [quizQuestion, setQuizQuestion] = React.useState(null);

    React.useEffect(() => {
        fetchWordOfDay();
    }, []);

    const fetchWordOfDay = async () => {
        try {
            const response = await fetch(`${CONFIG.API_URL}/api/word-of-day`);
            const data = await response.json();
            setWordOfDay(data);
        } catch (error) {
            console.error('Error fetching word of day:', error);
        }
    };

    const callClaude = async (userText) => {
        setIsLoading(true);
        try {
            const response = await fetch(`${CONFIG.API_URL}/api/translate`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    text: userText,
                    dialect: currentDialect
                })
            });

            const data = await response.json();

            if (data.error) {
                addMessage('bot', '❌ Error: ' + data.error);
            } else {
                const result = data.result;
                const formattedResponse = `
🎯 ${result.dialect_arabic}
📝 Romanization: ${result.romanization}
📖 Standard: ${result.standard_arabic}
💡 ${result.tutor_notes}`;

                addMessage('bot', formattedResponse);
                addToHistory(userText, result);
            }
        } catch (error) {
            addMessage('bot', '❌ Connection error. Make sure backend is running on http://localhost:8000');
            console.error('Error:', error);
        }
        setIsLoading(false);
    };

    const addMessage = (type, text) => {
        setMessages([...messages, {
            id: messages.length + 1,
            type,
            text
        }]);
    };

    const addToHistory = (original, result) => {
        setHistory([...history, {
            id: history.length + 1,
            original,
            dialect: currentDialect,
            ...result,
            timestamp: new Date()
        }]);
    };

    const generateRandomOptions = (correct) => {
        return [
            'خيار عشوائي 1',
            'خيار عشوائي 2'
        ];
    };

    const generateQuizQuestion = () => {
        if (history.length < 2) return;

        const randomEntry = history[Math.floor(Math.random() * history.length)];
        const options = [
            randomEntry.dialect_arabic,
            ...generateRandomOptions(randomEntry.dialect_arabic)
        ].sort(() => Math.random() - 0.5);

        setQuizQuestion({
            english: randomEntry.original,
            correct: randomEntry.dialect_arabic,
            options: options
        });
    };

    const handleAnswerQuiz = (selectedAnswer, correctAnswer) => {
        if (selectedAnswer === correctAnswer) {
            addMessage('bot', '🎉 Correct! Well done!');
        } else {
            addMessage('bot', `❌ Not quite. The correct answer is: ${correctAnswer}`);
        }
        setTimeout(() => generateQuizQuestion(), 1000);
    };

    const handleSendMessage = (text) => {
        addMessage('user', text);
        callClaude(text);
    };

    const handleDialectChange = (dialect) => {
        setCurrentDialect(dialect);
        addMessage('bot', `✅ Switched to ${CONFIG.DIALECTS[dialect].name} dialect!`);
    };

    return (
        <div className="container">
            <div className="header">
                <div>
                    <h1>🗣️ Arabic Dialect Translator</h1>
                    <p>Master multiple Arabic dialects with AI guidance</p>
                </div>
            </div>

            <DialectSelector 
                currentDialect={currentDialect}
                onDialectChange={handleDialectChange}
            />

            <TabsPanel
                activeTab={activeTab}
                onTabChange={setActiveTab}
                messages={messages}
                isLoading={isLoading}
                onSendMessage={handleSendMessage}
                history={history}
                wordOfDay={wordOfDay}
                quizQuestion={quizQuestion}
                onGenerateQuiz={generateQuizQuestion}
                onAnswerQuiz={handleAnswerQuiz}
            />
        </div>
    );
};

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);