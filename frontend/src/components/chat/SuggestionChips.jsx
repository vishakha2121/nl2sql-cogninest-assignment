import React from 'react'

const SuggestionChips = ({ suggestions, onSelect }) => {
  if (!suggestions || suggestions.length === 0) return null

  return (
    <div className="mt-4">
      <p className="text-xs text-gray-500 dark:text-gray-400 mb-2">Suggested questions:</p>
      <div className="flex flex-wrap gap-2">
        {suggestions.map((suggestion, index) => (
          <button
            key={index}
            onClick={() => onSelect(suggestion)}
            className="px-3 py-1 text-sm bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-300 rounded-full hover:bg-gray-200 dark:hover:bg-gray-700 transition"
          >
            {suggestion}
          </button>
        ))}
      </div>
    </div>
  )
}

export default SuggestionChips