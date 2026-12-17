
document.addEventListener('DOMContentLoaded', () => {
    // Initialize DOM elements
    const addressElement = document.getElementById('address');
    const balanceElement = document.getElementById('balance');
    const connectButton = document.getElementById('connectButton');
    const dropdownButton = document.getElementById('dropdownButton');
    const dropdownMenu = document.getElementById('dropdownMenu');
    const depositButton = document.getElementById('depositButton');
    const networkToggle = document.getElementById('networkToggle');
    const networkStatus = document.getElementById('networkStatus');

    // Verify elements exist
    if (!addressElement || !balanceElement || !connectButton || !dropdownButton || !dropdownMenu || !depositButton || !networkToggle || !networkStatus) {
        console.error('DOM elements missing');
        return;
    }

    // Network state
    let currentNetwork = 'ethereum';
    let web3, solana, connectedAccount;

    // Toggle dropdown visibility
    dropdownButton.addEventListener('click', () => {
        dropdownMenu.classList.toggle('hidden');
    });

    // Close dropdown when clicking outside
    document.addEventListener('click', (event) => {
        if (!dropdownButton.contains(event.target) && !dropdownMenu.contains(event.target)) {
            dropdownMenu.classList.add('hidden');
        }
    });

    // Network toggle
    networkToggle.addEventListener('click', () => {
        currentNetwork = currentNetwork === 'ethereum' ? 'solana' : 'ethereum';
        networkToggle.textContent = `Switch to ${currentNetwork === 'ethereum' ? 'Solana' : 'Ethereum'}`;
        networkStatus.textContent = `Current Network: ${currentNetwork.charAt(0).toUpperCase() + currentNetwork.slice(1)}`;
        resetDisplay();
    });

    async function connectWallet() {
        if (currentNetwork === 'ethereum') {
            await connectEthereumWallet();
        } else {
            await connectSolanaWallet();
        }
    }

    async function connectEthereumWallet() {
        if (typeof window.ethereum === 'undefined') {
            alert('Please install MetaMask.');
            addressElement.textContent = 'Wallet Address: MetaMask not detected';
            balanceElement.textContent = 'Balance: MetaMask not detected';
            return;
        }

        try {
            const accounts = await window.ethereum.request({ method: 'eth_requestAccounts' });
            connectedAccount = accounts[0];
            web3 = new Web3(window.ethereum);

            connectButton.textContent = 'Connected';
            connectButton.disabled = true;
            depositButton.disabled = false;
            addressElement.textContent = `Wallet Address: ${truncateAddress(connectedAccount)}`;

            await updateEthereumBalance();

            window.ethereum.on('accountsChanged', async (newAccounts) => {
                if (newAccounts.length > 0) {
                    connectedAccount = newAccounts[0];
                    addressElement.textContent = `Wallet Address: ${truncateAddress(connectedAccount)}`;
                    await updateEthereumBalance();
                } else {
                    resetDisplay();
                }
            });

            window.ethereum.on('chainChanged', () => window.location.reload());
        } catch (error) {
            console.error('Error connecting Ethereum wallet:', error);
            alert('Failed to connect wallet. Please try again.');
        }
    }

    async function connectSolanaWallet() {
        if (!window.solana || !window.solana.isPhantom) {
            alert('Please install Phantom wallet.');
            addressElement.textContent = 'Wallet Address: Phantom not detected';
            balanceElement.textContent = 'Balance: Phantom not detected';
            return;
        }

        try {
            const response = await window.solana.connect();
            connectedAccount = response.publicKey.toString();
            solana = window.solana;

            connectButton.textContent = 'Connected';
            connectButton.disabled = true;
            depositButton.disabled = false;
            addressElement.textContent = `Wallet Address: ${truncateAddress(connectedAccount)}`;

            await updateSolanaBalance();

            window.solana.on('accountChanged', async (newPublicKey) => {
                if (newPublicKey) {
                    connectedAccount = newPublicKey.toString();
                    addressElement.textContent = `Wallet Address: ${truncateAddress(connectedAccount)}`;
                    await updateSolanaBalance();
                } else {
                    resetDisplay();
                }
            });
        } catch (error) {
            console.error('Error connecting Solana wallet:', error);
            alert('Failed to connect wallet. Please try again.');
        }
    }

    async function updateEthereumBalance() {
        const balanceWei = await web3.eth.getBalance(connectedAccount);
        const balanceEth = web3.utils.fromWei(balanceWei, 'ether');
        balanceElement.textContent = `Balance: ${parseFloat(balanceEth).toFixed(4)} ETH`;
    }

    async function updateSolanaBalance() {
        const connection = new solanaWeb3.Connection(solanaWeb3.clusterApiUrl('devnet')); // Use 'devnet' for testing
        const balanceLamports = await connection.getBalance(new solanaWeb3.PublicKey(connectedAccount));
        const balanceSol = balanceLamports / solanaWeb3.LAMPORTS_PER_SOL;
        balanceElement.textContent = `Balance: ${balanceSol.toFixed(4)} SOL`;
    }

    async function initiateDeposit() {
        if (!connectedAccount) {
            alert('Please connect your wallet first.');
            return;
        }

        const usdAmount = prompt('Enter deposit amount in USD (minimum $100):');
        if (!usdAmount) return;

        const usdValue = parseFloat(usdAmount);
        if (isNaN(usdValue) || usdValue < 100) {
            alert('Invalid amount. Please enter a number of at least $100.');
            return;
        }

        if (currentNetwork === 'ethereum') {
            await depositEthereum(usdValue);
        } else {
            await depositSolana(usdValue);
        }
    }

    async function depositEthereum(usdValue) {
        try {
            const ethPrice = 3000; // USD per ETH
            const ethAmount = usdValue / ethPrice;
            const ethWei = web3.utils.toWei(ethAmount.toString(), 'ether');

            // Replace with your standard Ethereum address
            const depositAddress = '0x1234567890abcdef1234567890abcdef12345678';

            const tx = {
                from: connectedAccount,
                to: depositAddress,
                value: ethWei,
                gas: 21000 // Standard ETH transfer gas
            };

            const txHash = await window.ethereum.request({
                method: 'eth_sendTransaction',
                params: [tx]
            });

            alert(`Deposit initiated! Transaction hash: ${txHash}`);
            await updateEthereumBalance();
        } catch (error) {
            console.error('Ethereum deposit error:', error);
            alert('Deposit failed. Please check funds or network and try again.');
        }
    }

    async function depositSolana(usdValue) {
        try {
            const solPrice = 150; // USD per SOL
            const solAmount = usdValue / solPrice;
            const lamports = Math.floor(solAmount * solanaWeb3.LAMPORTS_PER_SOL);

            // Replace with your standard Solana address
            const depositAddress = 'YOUR_SOLANA_ADDRESS_HERE';

            const connection = new solanaWeb3.Connection(solanaWeb3.clusterApiUrl('devnet')); // Use 'devnet' for testing
            const toPublicKey = new solanaWeb3.PublicKey(depositAddress);

            const transaction = new solanaWeb3.Transaction().add(
                solanaWeb3.SystemProgram.transfer({
                    fromPubkey: new solanaWeb3.PublicKey(connectedAccount),
                    toPubkey: toPublicKey,
                    lamports
                })
            );

            const { blockhash } = await connection.getLatestBlockhash();
            transaction.recentBlockhash = blockhash;
            transaction.feePayer = new solanaWeb3.PublicKey(connectedAccount);

            const signed = await window.solana.signTransaction(transaction);
            const txid = await connection.sendRawTransaction(signed.serialize());

            alert(`Deposit initiated! Transaction ID: ${txid}`);
            await updateSolanaBalance();
        } catch (error) {
            console.error('Solana deposit error:', error);
            alert('Deposit failed. Please check funds or network and try again.');
        }
    }

    function resetDisplay() {
        connectButton.textContent = 'Connect Wallet';
        connectButton.disabled = false;
        depositButton.disabled = true;
        addressElement.textContent = 'Wallet Address: Not connected';
        balanceElement.textContent = 'Balance: Not connected';
        connectedAccount = null;
        web3 = null;
        solana = null;
    }

    function truncateAddress(address) {
        return `${address.slice(0, 6)}...${address.slice(-4)}`;
    }

    // Expose functions globally
    window.connectWallet = connectWallet;
    window.initiateDeposit = initiateDeposit;
});