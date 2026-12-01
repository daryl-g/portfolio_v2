<script lang="ts">
	import { resolve } from '$app/paths';

	// List of blog articles
	import articles from '#lib/data/articles_list.json';
</script>

<div class="shouldve-been-a-notebook">
	<div class="notebook-cover">
		<a
			class="finding-the-notebook"
			href="https://www.talking-tactics.com"
			target="_blank"
			rel="noopener noreferrer"
			aria-label="Talking Tactics logo"
		>
			<img
				src="https://substackcdn.com/image/fetch/$s_!I5H7!,e_trim:10:white/e_trim:10:transparent/h_40,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6f01cb50-e81b-42e9-8953-26efabeb0a0f_1000x261.png"
				alt="Talking Tactics logo"
				style="max-height:20px;"
			/>
		</a>
		<a
			class="regular-ramblings"
			href="https://www.talking-tactics.com/subscribe?utm_source=menu&simple=true&next=https%3A%2F%2Fwww.talking-tactics.com%2F"
			aria-label="Blog subscribe button"
		>
			<button type="button">Subscribe</button>
		</a>
	</div>
	<div class="whats-written-in-the-notebook">
		{#each [articles[0]] as article}
			<a
				href={article.link}
				target="_blank"
				rel="noopener"
				referrerpolicy="no-referrer-when-downgrade"
				class="just-wrote-yesterday"
			>
				<div class="just-stapled-an-image">
					<img src={article.title_img} alt={article.alt_img} />
				</div>
				<div class="whats-ive-just-written">
					<div class="the-latest-big-thingy-on-top">
						<h1>{article.title}</h1>
					</div>
					<div class="the-latest-bunch-of-small-words">
						<p>{article.desc}</p>
					</div>
					<div class="i-just-looked-at-the-clock">
						<p>{article.date}</p>
					</div>
				</div>
			</a>
		{/each}
		<div class="empty-gaps-in-this-day-and-age-smh">
			<hr class="the-actual-empty-gap" />
		</div>
		<div class="a-bunch-of-notebook-entries">
			{#each articles.slice(1) as article}
				<div class="a-few-pages-of-the-notebook">
					<a href={article.link} class="oooo-fancy-internet-thingy">
						<div class="thingies-at-the-top">
							<div class="big-thingy-on-top">
								<h1>{article.title}</h1>
							</div>
							<div class="bunch-of-small-words">
								<p>{article.desc}</p>
							</div>
							<div class="i-looked-at-the-calendar">
								<p>{article.date}</p>
							</div>
						</div>
						<div class="actions-being-described-with-words">
							<img src={article.title_img} alt={article.alt_img} width={150} height={150} />
						</div>
					</a>
					<div class="empty-gaps-in-this-day-and-age-smh">
						<hr class="the-actual-empty-gap" />
					</div>
				</div>
			{/each}
		</div>
	</div>
	<div class="why-is-this-notebook-so-long">
		<a
			class="fine-ill-look"
			href={resolve('showcase/blogging')}
			aria-label="View more articles button"
		>
			<button type="button">
				<p>View more</p>
				<span class="material-symbols-outlined">arrow_outward</span>
			</button>
		</a>
	</div>
</div>

<style>
	/* Styling the blog component like the current interface on Substack */
	.shouldve-been-a-notebook {
		display: flex;
		flex-direction: column;
		width: 100%;
		height: 100%;
		background-color: rgb(8, 8, 34);
		border-radius: 20px;
	}

	.shouldve-been-a-notebook p {
		font-family:
			system-ui,
			-apple-system,
			Roboto,
			'Open Sans',
			sans-serif;
	}

	/* Hide scrollbar */
	.whats-written-in-the-notebook::-webkit-scrollbar {
		width: 0px;
		background: transparent;
	}

	.whats-written-in-the-notebook {
		scrollbar-width: none;
		-ms-overflow-style: none;
	}

	/* Header styling */
	.notebook-cover {
		background-color: #050021;
		display: flex;
		justify-content: space-between;
		padding: 0.5rem 0.8rem;
		border-top-left-radius: 20px;
		border-top-right-radius: 20px;
	}

	.finding-the-notebook {
		margin-top: 0.2rem;
	}

	.notebook-cover > .regular-ramblings,
	.why-is-this-notebook-so-long {
		background-color: #90ee90;
		color: #363737;
		font-size: 0.8rem;
		font-weight: 500;
		padding: 0.4rem;
		border-radius: 10px;
	}

	.notebook-cover button,
	.why-is-this-notebook-so-long button {
		cursor: pointer;
	}

	/* View more button styling */
	.why-is-this-notebook-so-long {
		display: flex;
		width: fit-content;
		justify-content: end;
		margin: 0.5rem auto 0.5rem;
	}

	.why-is-this-notebook-so-long button {
		display: inline-flex;
		flex-direction: row;
		align-items: center;
		gap: 0.1rem;
		line-height: 1;
		margin-top: -0.5rem;
	}

	.why-is-this-notebook-so-long span {
		font-size: 1.2rem;
		padding-top: 0.2rem;
	}

	.why-is-this-notebook-so-long p {
		padding-top: 0.2rem;
		padding-left: 0.2rem;
	}

	/* the-actual-empty-gap styling */
	.empty-gaps-in-this-day-and-age-smh {
		padding: 4px 0;
		flex-direction: row;
	}

	.the-actual-empty-gap {
		appearance: none;
		background: 0 0;
		border-top: 1px solid #212138;
		width: 100%;
		height: 0;
		margin: 0;
		padding: 0;
	}

	/* Contents styling */
	.whats-written-in-the-notebook {
		flex: 1;
		min-height: 0;
		overflow-y: auto;
		padding: 0 0.8rem;
	}

	.whats-written-in-the-notebook a {
		display: grid;
		grid-template-columns: 1fr 72px;
		padding: 0;
		color: #d6d6df;
	}

	/* General contents styling */
	.whats-written-in-the-notebook > a > div > img {
		width: 100%;
		height: 100%;
		max-height: inherit;
		object-fit: cover;
	}

	.thingies-at-the-top,
	.whats-ive-just-written {
		gap: 4px;
		margin-right: 0.5rem;
	}

	.big-thingy-on-top h1,
	.the-latest-big-thingy-on-top h1 {
		font-family: 'Roboto Slab', sans-serif;
		font-weight: 700;
		line-height: calc(1em * 1.411764705882353);
	}

	.bunch-of-small-words p,
	.the-latest-bunch-of-small-words p {
		display: -webkit-box;
		-webkit-box-orient: vertical;
		-webkit-line-clamp: 2;
		line-clamp: 2;
		overflow: hidden;
		text-decoration: unset;
		font-size: 12px;
		line-height: 20px;
		margin: 0;
	}

	/* Latest article styling */
	.whats-written-in-the-notebook a.just-wrote-yesterday {
		display: flex;
		flex-direction: column;
	}

	.whats-ive-just-written {
		padding-top: 16px;
	}

	.the-latest-big-thingy-on-top {
		font-size: 18px;
		line-height: calc(1em * 1.2666666666666666);
	}

	.just-stapled-an-image {
		position: relative;
		aspect-ratio: 1.77778 / 1;
		width: 100%;
	}

	.just-stapled-an-image img {
		aspect-ratio: 1.77778 / 1;
	}

	/* Other oooo-fancy-internet-thingy styling */
	.a-bunch-of-notebook-entries {
		overflow: hidden;
	}

	.oooo-fancy-internet-thingy {
		margin-top: 0.5rem;
	}

	.big-thingy-on-top h1 {
		font-size: 14px;
	}

	.i-looked-at-the-calendar,
	.i-just-looked-at-the-clock {
		display: inline;
		text-transform: uppercase;
		text-decoration: unset;
		letter-spacing: 0.2px;
		color: #9c9ca7;
		font-weight: 500;
		font-size: 11px;
		line-height: 20px;
		margin: 0;
	}

	.actions-being-described-with-words {
		aspect-ratio: 1 / 1;
		width: 72px;
		height: 72px;
		border-radius: 12px;
		overflow: hidden;
	}

	.actions-being-described-with-words > img {
		aspect-ratio: 1 / 1;
		width: 100%;
		height: 100%;
		object-fit: cover;
	}
</style>
