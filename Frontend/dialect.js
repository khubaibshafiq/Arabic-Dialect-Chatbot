const DialectSelector = ({ currentDialect, onDialectChange }) => {
    return (
        <div className="dialects-section">
            {Object.entries(CONFIG.DIALECTS).map(([key, info]) => (
                <button
                    key={key}
                    onClick={() => onDialectChange(key)}
                    className={`dialect-btn ${currentDialect === key ? 'active' : ''}`}
                >
                    {info.flag} {info.name}
                </button>
            ))}
        </div>
    );
};