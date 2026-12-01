<script lang="ts">
	// Take option to display social links
	let { displayLinks = true }: { displayLinks?: boolean } = $props();
	let isLinks: string = $derived(displayLinks ? 'flex' : 'none');

	// Custom component
	import Divider from './Divider.svelte';

	// Lists of links
	import links from '#lib/data/footer_socials.json';
</script>

<footer class="thingy-at-the-bottom">
	<Divider thickness={'2px'} />
	<div class="thingies-inside-thingy-at-the-bottom">
		<div class="this-is-not-a-movie-ending">
			<div class="the-actual-person-that-makes-this">
				<p>© 2026 - Daryl Dao</p>
			</div>
			<div class="just-some-extra-words">
				<p>Made with ❤️ and a lot of electronic music. Like...a lot.</p>
			</div>
		</div>
		<div class="if-someone-wants-to-i-guess" style={`display: ${isLinks}`}>
			{#each links as link}
				<a
					href={link.link}
					aria-label={link.label}
					target="_blank"
					rel="noopener"
					referrerpolicy="no-referrer-when-downgrade"
				>
					<i class="fa-{link.pack} fa-{link.icon}"></i>
				</a>
			{/each}
		</div>
	</div>
</footer>

<style>
	.thingy-at-the-bottom {
		margin-top: 1.5rem;
	}

	.thingies-inside-thingy-at-the-bottom {
		margin: 1rem 0 2rem 0;
		display: flex;
		flex-direction: column;
		justify-content: space-between;
		gap: 1rem;
		width: 80dvw;
		margin-inline: auto;
	}

	.this-is-not-a-movie-ending p {
		font-family: 'Roboto Slab', sans-serif;
		font-weight: 500;
	}

	.the-actual-person-that-makes-this p {
		color: #ff4499;
		font-size: 1.2rem;
	}

	.just-some-extra-words {
		margin-top: 0.3rem;
	}

	.just-some-extra-words p {
		color: #8bbdda;
		font-size: 0.8rem;
	}

	.if-someone-wants-to-i-guess {
		gap: 0.8rem;
	}

	.if-someone-wants-to-i-guess a {
		color: #23b8d2;
		font-size: clamp(1.2rem, 2dvw, 1.5rem);
		transition: color 180ms ease;
	}

	.if-someone-wants-to-i-guess a:hover {
		color: #ff4499;
	}

	@media screen and (min-width: 1280px) {
		.thingy-at-the-bottom {
			display: none;
			visibility: hidden;
		}
	}

	@media screen and (max-width: 760px) {
		.if-someone-wants-to-i-guess {
			justify-content: center;
		}
	}

	@media screen and (min-width: 761px) {
		.thingies-inside-thingy-at-the-bottom {
			flex-direction: row;
		}

		.if-someone-wants-to-i-guess {
			justify-content: flex-end;
		}
	}
</style>
