<script lang="ts">
	import { resolve } from '$app/paths';
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Lost? | Daryl Dao | Portfolio</title>
</svelte:head>

<div class="you-are-at-the-wrong-place">
	<img
		src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/12/lando-norris-gulf-air.webp"
		alt="McLaren's Lando Norris drove off track at Sepang and behind the Gulf Air advertisement with the caption 'think different'."
	/>
	<div class="just-here-to-say-hi">
		<h3>Oh, hello!</h3>
		<p>
			Just like McLaren's Lando Norris here, you <b>think different</b>, and that's why you are
			special. So special, in fact, that I have no idea where you are.
		</p>
		<p>But not to worry, while I'm working on it, check out other contents from my portfolio!</p>
		<div class="lets-go-back-shall-we">
			<a href={resolve('/')}>
				<button type="button">
					Go back home
					<span class="material-symbols-outlined">arrow_back</span>
				</button>
			</a>
			<a href={resolve('/showcase')}>
				<button type="button">
					View my projects
					<span class="material-symbols-outlined">arrow_forward</span>
				</button>
			</a>
		</div>
	</div>
</div>

<style>
	.you-are-at-the-wrong-place {
		width: 90dvw;
		height: 90dvh;
		display: grid;
		grid-template-columns: auto;
		grid-template-rows: 1.5fr 1fr;
		gap: 2rem;
		align-items: center;
		margin-inline: auto;
	}

	.you-are-at-the-wrong-place img {
		width: auto;
		height: auto;
		border-radius: 20px;
	}

	.just-here-to-say-hi {
		display: flex;
		flex-direction: column;
		place-content: center;
		text-align: center;
		gap: 0.5rem;
	}

	.you-are-at-the-wrong-place h3,
	.you-are-at-the-wrong-place p {
		color: #fff;
		font-family: 'Inter', system-ui, sans-serif;
	}

	.you-are-at-the-wrong-place h3 {
		font-weight: 700;
		font-size: 1.6rem;
	}

	.you-are-at-the-wrong-place p {
		font-weight: 400;
		font-size: 1.2rem;
	}

	.lets-go-back-shall-we {
		display: flex;
		flex-direction: row;
		gap: 1rem;
		justify-content: center;
		margin-top: 1rem;
	}

	.lets-go-back-shall-we button {
		display: inline-flex;
		align-items: center;
		gap: 0.35rem;
		padding: 0.5rem 0.7rem;
		line-height: 1;
		color: #0a002b;
		background-color: #bb96f7;
		border-radius: 10px;
		cursor: pointer;
		transition:
			background-color 180ms ease,
			color 180ms ease;
	}

	.lets-go-back-shall-we button:hover,
	.lets-go-back-shall-we button:focus-within {
		background: none;
		color: #bb96f7;
	}

	@media (max-width: 767px) {
		.you-are-at-the-wrong-place {
			margin-top: 1.5rem;
		}
	}

	@media (min-width: 768px) {
		.you-are-at-the-wrong-place {
			grid-template-columns: 1.5fr 1fr;
			grid-template-rows: auto;
		}
	}
</style>
