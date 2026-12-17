// Web3.js
window.Web3 = class Web3 {
    constructor(provider) {
        this.provider = provider;
        this.utils = {
            toWei: function(value, unit) {
                return value * 1e18; // Simplified version
            },
            fromWei: function(value, unit) {
                return value / 1e18; // Simplified version
            },
            isAddress: function(address) {
                return /^0x[a-fA-F0-9]{40}$/.test(address);
            }
        };
        this.eth = {
            getBalance: async function(address) {
                // Simplified version
                return "0";
            },
            estimateGas: async function(tx) {
                return 21000; // Default gas limit
            },
            getProvider: () => this.provider,
            sendTransaction: async function(tx) {
                if (this.provider && this.provider.request) {
                    return this.provider.request({
                        method: 'eth_sendTransaction',
                        params: [tx]
                    });
                }
                return '0x0'; // Fallback mock transaction hash
            }
        };
    }
};

// Solana Web3.js
window.solanaWeb3 = (function() {
    return {
        LAMPORTS_PER_SOL: 1000000000,
        clusterApiUrl: function(network) {
            return network === 'devnet' ? 'https://api.devnet.solana.com' : 'https://api.mainnet-beta.solana.com';
        },
        Connection: class {
            constructor(endpoint) {
                this.endpoint = endpoint;
            }
            async getBalance(publicKey) {
                return 0; // Simplified version
            }
            async getLatestBlockhash() {
                return { blockhash: '0' }; // Simplified version
            }
            async sendRawTransaction(tx) {
                return '0'; // Simplified version
            }
        },
        PublicKey: class {
            constructor(key) {
                this.key = key;
            }
            toString() {
                return this.key;
            }
        },
        SystemProgram: {
            transfer: function(params) {
                return {
                    fromPubkey: params.fromPubkey,
                    toPubkey: params.toPubkey,
                    lamports: params.lamports
                };
            }
        },
        Transaction: class {
            constructor() {
                this.instructions = [];
            }
            add(instruction) {
                this.instructions.push(instruction);
                return this;
            }
        }
    };
})();

// Toastify
window.Toastify = (function() {
    return function(options) {
        const toast = document.createElement('div');
        toast.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: ${options.backgroundColor || '#333'};
            color: white;
            padding: 12px 24px;
            border-radius: 4px;
            z-index: 9999;
            box-shadow: 0 2px 5px rgba(0,0,0,0.2);
        `;
        toast.textContent = options.text;
        document.body.appendChild(toast);
        
        setTimeout(() => {
            toast.remove();
        }, options.duration || 3000);
        
        return {
            showToast: function() {
                // Already shown
            }
        };
    };
})();

// Web3Modal
window.Web3Modal = (function() {
    return class {
        constructor(options) {
            this.options = options;
        }
        async openModal() {
            // Simplified version - returns a basic provider
            return {
                request: async function(params) {
                    if (params.method === 'eth_requestAccounts') {
                        return ['0x0000000000000000000000000000000000000000'];
                    }
                    return null;
                },
                on: function(event, callback) {
                    // Simplified event handling
                }
            };
        }
        closeModal() {
            // Simplified version
        }
    };
})();

// Ethers.js
window.ethers = (function() {
    return {
        BrowserProvider: class {
            constructor(provider) {
                this.provider = provider;
            }
            async getSigner() {
                return {
                    getAddress: async function() {
                        return '0x0000000000000000000000000000000000000000';
                    },
                    getBalance: async function() {
                        return { toString: () => '0' };
                    },
                    estimateGas: async function(tx) {
                        return 21000;
                    },
                    sendTransaction: async function(tx) {
                        return { hash: '0x0' };
                    }
                };
            }
        },
        formatEther: function(value) {
            return (parseInt(value) / 1e18).toString();
        },
        parseEther: function(value) {
            return (parseFloat(value) * 1e18).toString();
        }
    };
})(); 