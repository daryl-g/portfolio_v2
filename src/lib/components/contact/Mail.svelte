<div class="pigeon-delivering-papers">
	<div class="finding-a-new-pigeon">
		<div class="pigeon-head">
			<h3>Let's connect!</h3>
		</div>
		<div class="pigeon-body">
			<div class="flight-direction">
				<p>Daryl Dao (daohoang.thai@gmail.com)</p>
				<hr />
			</div>
			<div class="writing-on-pigeon">
				<p>Let's connect!</p>
				<hr />
			</div>
			<div class="someones-writing">
				<span></span>
			</div>
		</div>
	</div>
	<a
		class="pigeon-feet"
		href="mailto:Daryl Dao<daohoang.thai@gmail.com>?subject=Let's connect!"
		target="_blank"
		rel="noopener noreferrer"
		referrerpolicy="no-referrer-when-downgrade"
	>
		<button type="button">
			<p>Email me</p>
			<span class="material-symbols-outlined">arrow_outward</span>
		</button>
	</a>
</div>

<style>
	.pigeon-delivering-papers {
		grid-area: mail;
		display: flex;
		flex-direction: column;
		height: fit-content;
		background-color: #d3d3d5;
		border-radius: inherit;
		user-select: none;
	}

	.pigeon-delivering-papers h3,
	.pigeon-delivering-papers p {
		font-family: 'Google Sans', sans-serif;
	}

	/* Mailbox styling */
	.finding-a-new-pigeon {
		padding: 1rem 1rem 0 1rem;
		border-radius: 20px;
	}

	.pigeon-head {
		height: 5%;
		background-color: #f0f4f9;
		border-top-left-radius: 10px;
		border-top-right-radius: 10px;
	}

	.pigeon-head h3 {
		font-size: clamp(0.8rem, 1dvw, 0.9rem);
		font-weight: 500;
		padding: 0.4rem 0.8rem;
	}

	.pigeon-body {
		height: 100%;
		background-color: #fff;
		font-size: clamp(0.65rem, 1dvw, 0.8rem);
		padding-bottom: 7%;
	}

	@media screen and (min-width: 1080px) {
		.pigeon-body {
			padding-bottom: 29%;
		}
	}

	.flight-direction,
	.writing-on-pigeon {
		padding-left: 0.8rem;
		padding-right: 0.8rem;
	}

	.flight-direction p,
	.writing-on-pigeon p {
		padding-top: 0.5rem;
		padding-bottom: 0.5rem;
	}

	.flight-direction hr,
	.writing-on-pigeon hr {
		border-color: #eceff1;
		height: 0.5px;
	}

	/* Typing text cursor animation */
	.someones-writing span {
		display: block;
		width: 1px;
		height: 1rem;
		margin: 0.6rem 0 0 0.8rem;
		background-color: #333;
		animation: cursor-blink 1s steps(2, start) infinite;
	}

	@keyframes cursor-blink {
		to {
			visibility: hidden;
		}
	}

	@media (prefers-reduced-motion: reduce) {
		.someones-writing span {
			animation: none;
		}
	}

	/* Button styling */
	.pigeon-feet {
		background-color: #d3d3d5;
		margin-top: auto;
		padding-top: 0.5rem;
		border-bottom-left-radius: 20px;
		border-bottom-right-radius: 20px;
	}

	.pigeon-feet button {
		display: flex;
		flex-direction: row;
		justify-content: center;
		width: 90%;
		margin-inline: auto;
		margin-bottom: 0.8rem;
		padding: 0.3rem 0;
		background-color: #1b61d1;
		color: #fff;
		border-radius: 20px;
		cursor: pointer;
	}

	.pigeon-feet p {
		font-size: clamp(0.9rem, 1dvw, 1rem);
	}

	.pigeon-feet > button > span {
		font-size: 1.5rem;
		margin-left: clamp(0.1rem, 1dvw, 0.5rem);
	}
</style>
