// Simple date picker initialization
document.addEventListener('DOMContentLoaded', function() {
    // Check if we have date fields
    const dateFields = document.querySelectorAll('input[type="date"]');
    
    if (dateFields.length > 0) {
        // Add basic date picker functionality
        dateFields.forEach(field => {
            // Set today's date as default if field is empty
            if (!field.value) {
                const today = new Date();
                const formattedDate = today.toISOString().split('T')[0];
                field.value = formattedDate;
            }
            
            // Add some styling
            field.style.padding = '10px';
            field.style.borderRadius = '5px';
            field.style.border = '1px solid #ccc';
        });
        
        console.log('Date fields initialized:', dateFields.length);
    }
});
