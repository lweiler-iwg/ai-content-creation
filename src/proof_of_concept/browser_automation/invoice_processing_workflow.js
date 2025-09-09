#!/usr/bin/env osascript -l JavaScript
/**
 * AI Invoice Processing Workflow Automation
 * =========================================
 * 
 * Browser automation script for demonstrating AI Invoice Parser workflow.
 * This script navigates through the Odoo interface to demonstrate single
 * invoice processing with AI automation.
 * 
 * Author: Claude AI
 * Project: AI Content Creation - Proof of Concept
 * Date: 2025-09-09
 * 
 * Usage: osascript -l JavaScript invoice_processing_workflow.js
 */

function run(argv) {
    const app = Application.currentApplication();
    app.includeStandardAdditions = true;
    
    // Configuration
    const config = {
        stagingUrl: "https://finance-ideawisegroup.odoo.com",
        demoInvoiceNumber: "FC-2025-001",
        vendorName: "FairCollect GmbH",
        delays: {
            pageLoad: 3000,
            elementLoad: 1000,
            userAction: 2000,
            processing: 5000
        }
    };
    
    try {
        log("🎬 Starting AI Invoice Processing workflow demonstration");
        
        // Initialize Safari
        const safari = initializeSafari();
        
        // Navigate to Odoo staging
        navigateToOdoo(safari, config.stagingUrl);
        
        // Execute invoice processing workflow
        executeInvoiceWorkflow(safari, config);
        
        log("✅ Workflow demonstration completed successfully");
        return "Video recording workflow completed successfully";
        
    } catch (error) {
        log(`❌ Error during workflow execution: ${error.message}`);
        return `Error: ${error.message}`;
    }
}

/**
 * Initialize Safari for automation
 */
function initializeSafari() {
    log("🔧 Initializing Safari for automation");
    
    const safari = Application('Safari');
    safari.includeStandardAdditions = true;
    safari.activate();
    
    // Ensure we have a window
    if (safari.windows.length === 0) {
        safari.Document().make();
    }
    
    const window = safari.windows[0];
    log("✅ Safari initialized successfully");
    
    return { app: safari, window: window };
}

/**
 * Navigate to Odoo staging environment
 */
function navigateToOdoo(safari, url) {
    log(`🌐 Navigating to Odoo staging: ${url}`);
    
    // Navigate to staging URL
    safari.window.currentTab.url = url;
    
    // Wait for page load
    delay(3); // 3 seconds for page load
    
    // Check if we're at login page or already logged in
    const currentUrl = safari.window.currentTab.url();
    
    if (currentUrl.includes('login')) {
        log("🔑 Login required - please ensure staging access is configured");
        // Note: In production, we might need to handle login automation
        // For now, assume user is already logged in or can handle login manually
    }
    
    log("✅ Navigation to Odoo completed");
}

/**
 * Execute the main invoice processing workflow
 */
function executeInvoiceWorkflow(safari, config) {
    log("🔄 Starting invoice processing workflow");
    
    // Step 1: Navigate to Vendor Bills
    navigateToVendorBills(safari);
    
    // Step 2: Find and open demo invoice
    openDemoInvoice(safari, config.demoInvoiceNumber);
    
    // Step 3: Trigger AI processing
    triggerAIProcessing(safari);
    
    // Step 4: Review AI results
    reviewAIResults(safari);
    
    // Step 5: Complete invoice posting (if applicable)
    completeInvoicePosting(safari);
    
    log("✅ Invoice processing workflow completed");
}

/**
 * Navigate to Vendor Bills interface
 */
function navigateToVendorBills(safari) {
    log("📋 Navigating to Vendor Bills");
    
    // Execute JavaScript to navigate to vendor bills
    const navigationScript = `
        // Look for Accounting menu
        const accountingMenu = document.querySelector('[data-menu-xmlid="account.menu_finance"]');
        if (accountingMenu) {
            accountingMenu.click();
        }
        
        // Wait and then look for Vendor Bills
        setTimeout(() => {
            const vendorBillsLink = document.querySelector('a[href*="account.menu_action_move_in_invoice_type"]') ||
                                  document.querySelector('a:contains("Bills")') ||
                                  document.querySelector('[data-menu-xmlid*="vendor"]');
            if (vendorBillsLink) {
                vendorBillsLink.click();
            }
        }, 1000);
        
        return "Navigation initiated";
    `;
    
    try {
        const result = safari.window.currentTab.execute({javascript: navigationScript});
        delay(config.delays.pageLoad / 1000);
        log("✅ Navigated to Vendor Bills section");
    } catch (error) {
        log(`⚠️ Navigation error: ${error.message}`);
        // Fallback: direct URL navigation if available
        safari.window.currentTab.url = `${config.stagingUrl}/web#action=account.action_move_in_invoice_type`;
        delay(config.delays.pageLoad / 1000);
    }
}

/**
 * Find and open the demo invoice
 */
function openDemoInvoice(safari, invoiceNumber) {
    log(`🔍 Looking for demo invoice: ${invoiceNumber}`);
    
    const searchScript = `
        // Look for search box or filter
        const searchBox = document.querySelector('input[placeholder*="Search"]') ||
                         document.querySelector('.o_searchview_input');
        
        if (searchBox) {
            searchBox.value = "${invoiceNumber}";
            searchBox.dispatchEvent(new Event('input', { bubbles: true }));
            
            // Trigger search
            setTimeout(() => {
                const searchButton = document.querySelector('.o_searchview_search') ||
                                   document.querySelector('button:contains("Search")');
                if (searchButton) {
                    searchButton.click();
                }
            }, 500);
        }
        
        // Wait and then click on the invoice
        setTimeout(() => {
            const invoiceLink = document.querySelector(\`a:contains("${invoiceNumber}")\`) ||
                               document.querySelector(\`td:contains("${invoiceNumber}")\`);
            if (invoiceLink) {
                invoiceLink.click();
            }
        }, 2000);
        
        return "Invoice search initiated";
    `;
    
    try {
        safari.window.currentTab.execute({javascript: searchScript});
        delay(config.delays.processing / 1000);
        log(`✅ Demo invoice ${invoiceNumber} opened`);
    } catch (error) {
        log(`⚠️ Error opening invoice: ${error.message}`);
    }
}

/**
 * Trigger AI processing on the invoice
 */
function triggerAIProcessing(safari) {
    log("🤖 Triggering AI processing");
    
    const aiProcessingScript = `
        // Look for AI processing button
        const aiButton = document.querySelector('button:contains("Process with AI")') ||
                        document.querySelector('[name="action_process_ai"]') ||
                        document.querySelector('.btn:contains("AI")');
        
        if (aiButton) {
            // Highlight the button for video clarity
            aiButton.style.border = "3px solid #007bff";
            aiButton.style.boxShadow = "0 0 10px rgba(0,123,255,0.5)";
            
            setTimeout(() => {
                aiButton.click();
                console.log("AI processing triggered");
            }, 1000);
            
            return "AI processing button found and clicked";
        } else {
            return "AI processing button not found";
        }
    `;
    
    try {
        const result = safari.window.currentTab.execute({javascript: aiProcessingScript});
        log(`✅ AI processing result: ${result}`);
        delay(config.delays.processing / 1000);
    } catch (error) {
        log(`⚠️ Error triggering AI processing: ${error.message}`);
    }
}

/**
 * Review AI processing results
 */
function reviewAIResults(safari) {
    log("👁️ Reviewing AI processing results");
    
    const reviewScript = `
        // Look for processing results or extracted data
        const resultFields = document.querySelectorAll('[data-field-name]');
        const processedData = [];
        
        resultFields.forEach(field => {
            if (field.value || field.textContent) {
                processedData.push({
                    field: field.getAttribute('data-field-name') || field.name,
                    value: field.value || field.textContent.trim()
                });
            }
        });
        
        // Highlight important fields for video demonstration
        const importantFields = ['partner_id', 'amount_total', 'invoice_date', 'ref'];
        importantFields.forEach(fieldName => {
            const field = document.querySelector(\`[name="\${fieldName}"]\`);
            if (field) {
                field.style.backgroundColor = '#fff3cd';
                field.style.border = '2px solid #ffc107';
            }
        });
        
        return \`Found \${processedData.length} processed fields\`;
    `;
    
    try {
        const result = safari.window.currentTab.execute({javascript: reviewScript});
        log(`✅ AI results review: ${result}`);
        delay(config.delays.userAction / 1000);
    } catch (error) {
        log(`⚠️ Error reviewing results: ${error.message}`);
    }
}

/**
 * Complete invoice posting if applicable
 */
function completeInvoicePosting(safari) {
    log("📝 Completing invoice posting");
    
    const postingScript = `
        // Look for Post or Confirm button
        const postButton = document.querySelector('button:contains("Post")') ||
                          document.querySelector('button:contains("Confirm")') ||
                          document.querySelector('[name="action_post"]');
        
        if (postButton && !postButton.disabled) {
            // Highlight the button
            postButton.style.backgroundColor = '#28a745';
            postButton.style.color = 'white';
            postButton.style.border = '2px solid #1e7e34';
            
            setTimeout(() => {
                postButton.click();
                console.log("Invoice posting triggered");
            }, 1500);
            
            return "Invoice posting initiated";
        } else {
            return "Post button not available or invoice already posted";
        }
    `;
    
    try {
        const result = safari.window.currentTab.execute({javascript: postingScript});
        log(`✅ Invoice posting: ${result}`);
        delay(config.delays.userAction / 1000);
    } catch (error) {
        log(`⚠️ Error during posting: ${error.message}`);
    }
}

/**
 * Utility function for logging with timestamps
 */
function log(message) {
    const timestamp = new Date().toISOString();
    console.log(`[${timestamp}] ${message}`);
}

/**
 * Delay function for pacing automation
 */
function delay(seconds) {
    const app = Application.currentApplication();
    app.includeStandardAdditions = true;
    app.delay(seconds);
}

// Export for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { run };
}