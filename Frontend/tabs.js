const TabsPanel = ({ 
    activeTab, 
    onTabChange, 
    messages, 
    isLoading, 
    onSendMessage,
    history,
    wordOfDay,
    quizQuestion,
    onGenerateQuiz,
    onAnswerQuiz
}) => {
    return (
        <>
            <div className="tabs-section">
                {['chat', 'history', 'word-of-day', 'quiz'].map(tab => (
                    <button
                        key={tab}
                        onClick={() => onTabChange(tab)}
                        className={`tab-btn ${activeTab === tab ? 'active' : ''}`}
                    >
                        {tab === 'chat' && '💬 Chat'}
                        {tab === 'history' && '📚 History'}
                        {tab === 'word-of-day' && '✨ Word of Day'}
                        {tab === 'quiz' && '🎓 Quiz'}
                    </button>
                ))}
            </div>

            <div className="content">
                {activeTab === 'chat' && (
                    <ChatBox 
                        messages={messages}
                        isLoading={isLoading}
                        onSendMessage={onSendMessage}
                    />
                )}

                {activeTab === 'history' && (
                    <div>
                        <h2>Translation History</h2>
                        {history.length === 0 ? (
                            <p className="no-content">No translations yet. Start chatting!</p>
                        ) : (
                            <div className="history-list">
                                {history.map(entry => (
                                    <div key={entry.id} className="history-card">
                                        <p className="original">{entry.original}</p>
                                        <p className="arabic">{entry.dialect_arabic}</p>
                                        <p className="romanization">{entry.romanization}</p>
                                    </div>
                                ))}
                            </div>
                        )}
                    </div>
                )}

                {activeTab === 'word-of-day' && (
                    <div className="word-of-day">
                        <h2>✨ Word of the Day</h2>
                        {wordOfDay ? (
                            <>
                                <div className="word-card">
                                    <p className="word-arabic">{wordOfDay.word_arabic}</p>
                                    <div className="word-row">
                                        <span className="word-row-label">Romanization:</span> {wordOfDay.romanization}
                                    </div>
                                    <div className="word-row">
                                        <span className="word-row-label">Meaning:</span> {wordOfDay.english_meaning}
                                    </div>
                                    <div className="word-row">
                                        <span className="word-row-label">Example:</span> {wordOfDay.example_sentence}
                                    </div>
                                </div>
                                <div className="fun-fact-box">
                                    💡 {wordOfDay.fun_fact}
                                </div>
                            </>
                        ) : (
                            <p className="no-content">Loading word of the day...</p>
                        )}
                    </div>
                )}

                {activeTab === 'quiz' && (
                    <div className="quiz-container">
                        <h2>🎓 Quiz Mode</h2>
                        {history.length < 2 ? (
                            <p className="quiz-message">
                                Translate at least 2 phrases to unlock quiz mode!
                            </p>
                        ) : quizQuestion ? (
                            <div className="quiz-card">
                                <p className="quiz-question">How do you say this in your selected dialect?</p>
                                <p className="quiz-english">"{quizQuestion.english}"</p>
                                <div className="quiz-options">
                                    {quizQuestion.options.map((option, idx) => (
                                        <button
                                            key={idx}
                                            onClick={() => onAnswerQuiz(option, quizQuestion.correct)}
                                            className="quiz-option"
                                        >
                                            {option}
                                        </button>
                                    ))}
                                </div>
                            </div>
                        ) : (
                            <button 
                                onClick={onGenerateQuiz}
                                className="quiz-start-btn"
                            >
                                Start Quiz
                            </button>
                        )}
                    </div>
                )}
            </div>
        </>
    );
};