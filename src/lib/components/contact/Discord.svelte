<div class="content-squeezing-thingy">
	<div class="containing-the-replica">
		<div class="image-that-shows-what-one-looks-like">
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/bafkreidyzjmxmrtt2gpnqa7nqb6z2t7xruifzt4ftdiwrcxmnzavdzigvu.webp"
				alt="Max-Verstappen-answering-a-question"
			/>
		</div>
		<div class="more-things-next-to-img">
			<div class="mein-name">
				<h3>Daryl</h3>
			</div>
			<ul class="mein-notes">
				<li>
					<p>
						Hi there! I might not be here often, but you can find me in other corners of the
						internet.
					</p>
				</li>
				<li>
					<p>But please reach out nonetheless and I will try to answer as soon as possible!</p>
				</li>
			</ul>
		</div>
	</div>
	<div class="area-to-type-things-in">
		<div class="patiently-waiting">
			{#each { length: 3 }}
				<div class="fancy-bouncy-circles">
					<span class="material-symbols-outlined">circle</span>
				</div>
			{/each}
			<p>User is typing</p>
		</div>
		<div class="actual-typing-area">
			<div class="adding-things">
				<span class="material-symbols-outlined">add</span>
			</div>
			<p>Message Daryl</p>
			<div class="but-why-tho">
				<span class="material-symbols-outlined">send</span>
			</div>
		</div>
	</div>
</div>

<style>
	/* Message box styling */
	.content-squeezing-thingy {
		grid-area: discord;
		display: flex;
		flex-direction: column;
		min-height: 2.75rem;
		padding: 1rem;
		background: linear-gradient(45deg, #19153c, #04010a);
		border-radius: inherit;
		word-wrap: break-word;
	}

	@media (min-width: 1080px) {
		.content-squeezing-thingy {
			grid-column: 1 / span 2;
		}
	}

	.containing-the-replica {
		display: flex;
		user-select: text;
	}

	.image-that-shows-what-one-looks-like {
		height: 40px;
		aspect-ratio: 1 / 1;
		inset-inline-start: 16px;
		margin-top: 0.125rem;
		margin-right: 0.8rem;
	}

	.image-that-shows-what-one-looks-like img {
		border-radius: 50%;
	}

	.more-things-next-to-img {
		color: #dbdee1;
		display: flex;
		flex-direction: column;
	}

	.mein-name {
		margin-bottom: 0.1rem;
	}

	.mein-name h3 {
		display: inline;
		position: relative;
		vertical-align: baseline;
		font-size: 1rem;
		font-weight: 600;
		line-height: 1.375rem;
	}

	.mein-notes {
		display: flex;
		flex-direction: column;
		gap: 0.3rem;
	}

	.mein-notes p {
		color: #b5bac1;
		font-size: clamp(0.9rem, 1dvw, 1rem);
		line-height: 1.375rem;
		word-wrap: break-word;
	}

	/* Typing indicator styling */
	.material-symbols-outlined {
		font-variation-settings: 'FILL' 1;
	}

	.patiently-waiting {
		color: #d8d8f7;
		display: flex;
		flex-direction: row;
		margin-top: 1rem;
	}

	.patiently-waiting p {
		height: 10%;
		margin: 0.4rem 0 0 0.4rem;
		font-size: 0.7rem;
		opacity: 0.75;
	}

	/* Typing animation */
	.fancy-bouncy-circles span {
		display: inline-block;
		font-size: 0.5rem;
		opacity: 0.75;
		animation: typing-bounce 1.2s ease-in-out infinite;
	}

	.fancy-bouncy-circles:nth-child(1) span {
		animation-delay: 0s;
	}

	.fancy-bouncy-circles:nth-child(2) span {
		animation-delay: 0.15s;
	}

	.fancy-bouncy-circles:nth-child(3) span {
		animation-delay: 0.3s;
	}

	@keyframes typing-bounce {
		0%,
		60%,
		100% {
			transform: translateY(0);
			opacity: 0.5;
		}
		30% {
			transform: translateY(-4px);
			opacity: 1;
		}
	}

	@media (prefers-reduced-motion: reduce) {
		.fancy-bouncy-circles span {
			animation: none;
		}
	}

	/* Message box styling */
	.actual-typing-area {
		display: flex;
		flex-direction: row;
		justify-content: space-between;
		text-align: start;
		margin-top: 0.3rem;
		padding: 0.5rem;
		background-color: #1a163f;
		border-radius: 10px;
		user-select: text;
	}

	.actual-typing-area span {
		width: 20px;
		height: 20px;
	}

	.actual-typing-area p {
		color: #d8d8f7;
		font-family: 'Noto Sans', system-ui, sans-serif;
		font-weight: 300;
		opacity: 0.3;
		margin-top: 0.6rem;
		line-height: 1.375rem;
	}

	.adding-things {
		color: #abacb2;
		border-radius: 20%;
		padding: 0.5rem 0.6rem 0.2rem 0.2rem;
		cursor: pointer;
	}

	.but-why-tho {
		color: white;
		background-color: #5865f2;
		border-radius: 20%;
		padding: 0.5rem 0.6rem 0.2rem 0.5rem;
		cursor: pointer;
	}
</style>
